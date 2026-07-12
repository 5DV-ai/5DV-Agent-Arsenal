# UAC Bypass — Detection & Hardening (Blue Team)

> **AI LOAD INSTRUCTION**: Load this for **defending against** UAC bypass — detection engineering, telemetry, and hardening. This is the blue-team counterpart to `UAC_BYPASS_METHODS.md`. Use when the task is monitoring, hunting, incident response, or reducing attack surface for **MITRE ATT&CK T1548.002 (Abuse Elevation Control Mechanism: Bypass User Account Control)**. Safe to keep on disk — it contains no runnable exploit payloads.

---

## 1. Why these bypasses exist (and why most can't just be "patched")

UAC auto-elevation is a *convenience*, not a security boundary — Microsoft has stated this publicly for years. Certain signed Windows binaries auto-elevate without a consent prompt and read configuration from user-writable locations (`HKCU`, environment variables, their own directory). A medium-integrity process the user already controls can influence that configuration, so the elevated binary does the attacker's bidding. Because auto-elevation is a design feature, the durable defense is **detection + surface reduction**, not waiting for a fix.

**Bottom line for defenders:** treat a medium→high integrity transition with no `consent.exe` prompt as suspicious by default.

---

## 2. Detection matrix (technique → highest-signal telemetry)

| Technique | Watch for | Data source |
|---|---|---|
| `fodhelper.exe` | Writes to `HKCU\Software\Classes\ms-settings\Shell\Open\command`; `fodhelper.exe` spawning a non-`SystemSettings.exe` child | Sysmon 13 (RegistryValueSet) + Sysmon 1 (ProcessCreate) |
| `computerdefaults.exe` | Same `ms-settings\Shell\Open\command` hijack; `computerdefaults.exe` with unexpected child | Sysmon 13 + 1 |
| `eventvwr.exe` | Writes to `HKCU\Software\Classes\mscfile\shell\open\command`; `eventvwr.exe` spawning cmd/powershell | Sysmon 13 + 1 |
| `sdclt.exe` | Writes to `HKCU\Software\Classes\Folder\shell\open\command` or `HKCU\Software\Classes\exefile\shell\...`; App Paths under HKCU | Sysmon 13 + 1 |
| `SilentCleanup` / DiskCleanup | `schtasks` run of `\Microsoft\Windows\DiskCleanup\SilentCleanup` while `%windir%`/`%TEMP%` env is user-redirected; `dismhost.exe` with abnormal parent path | Sysmon 1 + 4688 (env in command line) |
| Mock trusted directory | Creation of directories containing a **trailing space** or `C:\Windows ` / `\Windows \System32`; auto-elevate binary loading a DLL from a non-System32 path | Sysmon 11 (FileCreate) + Sysmon 7 (ImageLoad) |
| `cmstp.exe` | `cmstp.exe` invoked with an `.inf` from a user-writable path; COM elevation moniker use | Sysmon 1 + 7 |
| `wsreset.exe` | `HKCU\Software\Classes\AppX...\Shell\open\command` hijack; `wsreset.exe` spawning a shell | Sysmon 13 + 1 |
| UACME (`Akagi`) | Known DLL names/exports, injected threads into auto-elevate processes, `dllhost.exe`/`dccw.exe` anomalies | Defender/EDR signatures + Sysmon 8 (CreateRemoteThread) |

**The unifying tells** (write one rule that catches the class, not eight rules that catch instances):
1. A **write to `HKCU\Software\Classes\...\shell\open\command`** — legitimate software almost never does this at runtime.
2. An **auto-elevating signed binary spawning a shell or script host** (`cmd`, `powershell`, `wscript`, `mshta`, `rundll32`).
3. **New filesystem paths with trailing spaces** or lookalike system directories.
4. **DLL loads by an auto-elevate binary from outside `System32`.**

---

## 3. Sysmon config priorities

Ensure your Sysmon config is not filtering these out:

- **Event 13 (RegistryValueSet):** include `HKCU\Software\Classes\` subtree — specifically `ms-settings`, `mscfile`, `Folder`, `exefile`, `AppX*`, and any `\shell\open\command`.
- **Event 1 (ProcessCreate):** capture full command line and `ParentImage`. Build a watchlist of auto-elevate binaries as parents: `fodhelper.exe`, `computerdefaults.exe`, `eventvwr.exe`, `sdclt.exe`, `wsreset.exe`, `cmstp.exe`, `slui.exe`, `dccw.exe`.
- **Event 11 (FileCreate):** flag `TargetFilename` matching `*Windows \*` (trailing space) and mock-System32 paths.
- **Event 7 (ImageLoad):** for the auto-elevate binaries, alert on `ImageLoaded` outside `C:\Windows\System32\`.

---

## 4. Example hunt logic (pseudo-detection, tune to your SIEM)

**Registry hijack of auto-elevate handler:**
```
EventID = 13
AND TargetObject matches "HKU\\.*\\Software\\Classes\\(ms-settings|mscfile|Folder|exefile|AppX.*)\\.*shell\\open\\command"
```

**Auto-elevate binary spawning a shell:**
```
EventID = 1
AND ParentImage in (fodhelper.exe, computerdefaults.exe, eventvwr.exe, sdclt.exe, wsreset.exe, cmstp.exe)
AND Image in (cmd.exe, powershell.exe, pwsh.exe, wscript.exe, cscript.exe, mshta.exe, rundll32.exe, regsvr32.exe)
```

**Trailing-space / mock directory creation:**
```
EventID in (1, 11)
AND (TargetFilename matches ".*Windows \\.*" OR CommandLine matches ".*\"C:\\Windows \\.*")
```

**Env-redirected SilentCleanup:**
```
EventID = 1
AND Image ends_with "dismhost.exe"
AND ParentImage ends_with "svchost.exe"   // scheduled-task host
AND (prior process set windir/TEMP to a user-writable path)   // correlate on user + short window
```

Any of these firing on a workstation with no admin activity is high-fidelity.

---

## 5. Hardening / surface reduction (ranked by impact)

1. **Set UAC to "Always notify."** Registry: `ConsentPromptBehaviorAdmin = 2` and `PromptOnSecureDesktop = 1`. This forces the secure-desktop prompt even for auto-elevate paths and kills most fodhelper-class bypasses outright. This is the single biggest win.
2. **Remove standing local-admin membership.** These are *bypass-the-prompt* techniques — they only elevate a token the user already has. A standard user gains nothing. Enforce least privilege; use LAPS + just-in-time admin.
3. **Enable Microsoft Defender ASR rules** — notably *Block credential stealing* and *Block process creations originating from PSExec/WMI*, plus keep cloud-delivered protection + PUA on. Defender's signatures already catch UACME and the common binary hijacks (this is exactly why the offensive doc gets quarantined).
4. **App control (WDAC / AppLocker)** — block execution from user-writable paths and restrict script hosts (`mshta`, `wscript`, `cscript`) and `cmstp.exe` where not needed.
5. **Audit/deny writes to `HKCU\Software\Classes\...\shell\open\command`** via monitoring; there's no legitimate runtime reason for arbitrary processes to set these.
6. **Attack-surface for the specific binaries:** where operationally acceptable, restrict/monitor `cmstp.exe`, `wsreset.exe`, and legacy elevate helpers with WDAC.

---

## 6. Incident response quick triage

If you suspect a UAC bypass fired:
1. Pull Sysmon 13 for the user in the window — look for the `\shell\open\command` write and note the payload path.
2. Pull the child process of the auto-elevate binary — that's the attacker's command.
3. Check for **cleanup**: these techniques delete the hijack key after firing, so absence of the key does **not** mean it didn't happen — the registry *write* event is your durable evidence, not the current key state.
4. Contain: isolate host, rotate any secrets the elevated process could reach, and hunt laterally for what the now-high-integrity process did next.

---

## 7. References (public, authoritative)

- **MITRE ATT&CK T1548.002** — Bypass User Account Control (detections, mitigations, procedure examples).
- **`hfiref0x/UACME`** — the canonical open-source catalog these techniques map to; useful for defenders to enumerate method numbers and IOCs.
- **Microsoft Docs** — "How User Account Control works" and the `ConsentPromptBehaviorAdmin` / `PromptOnSecureDesktop` policy reference.
- **Sysmon** (Sysinternals) — event schema for IDs 1, 7, 11, 13.

> Provenance note: this defensive companion was authored 2026-07-12 alongside the offensive `UAC_BYPASS_METHODS.md` reference in this skill. It reframes the same technique set as detection + hardening guidance and intentionally contains no copy-run exploitation payloads, so it is safe to store on disk and share.
