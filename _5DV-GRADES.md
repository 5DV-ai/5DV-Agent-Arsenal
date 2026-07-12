# 5DV Arsenal Grades

Static quality grades for every cataloged component, per `_5DV-COMPONENT-QUALITY-STANDARD.md`.
Grades measure documentation/structure quality, **not** runtime behavior. Regenerate with:
`python _catalog/grade_components.py && python _catalog/build_catalog.py`

| Letter | Band | Meaning |
|---|---|---|
| A | ready (90-100) | Reuse after environment checks |
| B | solid (75-89) | Useful; limited gaps |
| C | average (55-74) | Works, but has execution/verification gaps — default upgrade pool |
| D | weak (30-54) | Incomplete or hard to validate — repair before relying on it |
| F | unsafe/broken candidate (0-29) | Do not use until investigated |
| U | ungraded | No markdown doc to score |

## Distribution

| Band | Count | Share |
|---|---|---|
| A (ready) | 1303 | 16.8% |
| B (solid) | 1743 | 22.4% |
| C (average) | 3802 | 48.9% |
| D (weak) | 550 | 7.1% |
| F (unsafe-or-broken-candidate) | 2 | 0.0% |
| U (ungraded) | 373 | 4.8% |

## Worst 50 (upgrade first)

| Grade | Score | Component | Doc |
|---|---|---|---|
| F | 20 | `boilerplate:landing-page-templates/placeholders` | 5DV-Misc/boilerplates/landing-page-templates/placeholders/README.md |
| F | 27 | `skill:productivity-knowledge/knowledge-research/web-search-exa` | 5DV-Skillz/productivity-knowledge/knowledge-research/web-search-exa/SKILL.md |
| D | 30 | `rule:ai-engineering/llm-integration/genaiscript.instructions.md` | 5DV-Rulez/ai-engineering/llm-integration/genaiscript.instructions.md |
| D | 30 | `rule:software-engineering/dev-workflow/cmake-vcpkg.instructions.md` | 5DV-Rulez/software-engineering/dev-workflow/cmake-vcpkg.instructions.md |
| D | 30 | `rule:software-engineering/languages/azure-functions-typescript.instructions.md` | 5DV-Rulez/software-engineering/languages/azure-functions-typescript.instructions.md |
| D | 32 | `skill:ai-engineering/agent-development/claude_bridge` | 5DV-Skillz/ai-engineering/agent-development/claude_bridge/SKILL.md |
| D | 35 | `agent-team:ai-engineering/agent-development/windows-use-autonomous-agent` | 5DV-Agentz/ai-engineering/agent-development/windows-use-autonomous-agent/README.md |
| D | 35 | `prompt:5DV-Promptz/ai-engineering/prompt-engineering/magicpath-landing-pages-task-prompt.md` | 5DV-Promptz/ai-engineering/prompt-engineering/magicpath-landing-pages-task-prompt.md |
| D | 35 | `rule:ai-engineering/github-copilot/copilot-thought-logging.instructions.md` | 5DV-Rulez/ai-engineering/github-copilot/copilot-thought-logging.instructions.md |
| D | 35 | `rule:software-engineering/desktop-tooling/dotnet-wpf.instructions.md` | 5DV-Rulez/software-engineering/desktop-tooling/dotnet-wpf.instructions.md |
| D | 40 | `agent-team:productivity-knowledge/lifestyle-consumer/ai-breakup-recovery-agent` | 5DV-Agentz/productivity-knowledge/lifestyle-consumer/ai-breakup-recovery-agent/README.md |
| D | 40 | `agent-team:productivity-knowledge/lifestyle-consumer/ai-travel-planner-agent-team` | 5DV-Agentz/productivity-knowledge/lifestyle-consumer/ai-travel-planner-agent-team/README.md |
| D | 40 | `agent:ai-engineering/agent-development/meta-agentic-project-scaffold.agent` | 5DV-Agentz/ai-engineering/agent-development/meta-agentic-project-scaffold.agent.md |
| D | 40 | `agent:ai-engineering/agent-development/references` | 5DV-Agentz/ai-engineering/agent-development/references.md |
| D | 40 | `agent:ai-engineering/prompt-engineering/prompt-engineer.agent` | 5DV-Agentz/ai-engineering/prompt-engineering/prompt-engineer.agent.md |
| D | 40 | `agent:cloud-infrastructure/devops-cicd/octopus-deploy-release-notes-mcp.agent` | 5DV-Agentz/cloud-infrastructure/devops-cicd/octopus-deploy-release-notes-mcp.agent.md |
| D | 40 | `agent:cloud-infrastructure/observability-sre/pagerduty-incident-responder.agent` | 5DV-Agentz/cloud-infrastructure/observability-sre/pagerduty-incident-responder.agent.md |
| D | 40 | `agent:data-analytics/databases/ms-sql-dba.agent` | 5DV-Agentz/data-analytics/databases/ms-sql-dba.agent.md |
| D | 40 | `agent:data-analytics/databases/postgresql-dba.agent` | 5DV-Agentz/data-analytics/databases/postgresql-dba.agent.md |
| D | 40 | `agent:productivity-knowledge/project-management/specification.agent` | 5DV-Agentz/productivity-knowledge/project-management/specification.agent.md |
| D | 40 | `agent:software-engineering/code-quality/gilfoyle.agent` | 5DV-Agentz/software-engineering/code-quality/gilfoyle.agent.md |
| D | 40 | `agent:software-engineering/frontend-web/lingodotdev-i18n.agent` | 5DV-Agentz/software-engineering/frontend-web/lingodotdev-i18n.agent.md |
| D | 40 | `boilerplate:llm-app-tutorials/resume_job_matcher` | 5DV-Misc/boilerplates/llm-app-tutorials/resume_job_matcher/README.md |
| D | 40 | `boilerplate:rag_tutorials/agentic_rag_gpt5` | 5DV-Misc/boilerplates/rag_tutorials/agentic_rag_gpt5/README.md |
| D | 40 | `boilerplate:rag_tutorials/ai_blog_search` | 5DV-Misc/boilerplates/rag_tutorials/ai_blog_search/README.md |
| D | 40 | `boilerplate:rag_tutorials/rag_chain` | 5DV-Misc/boilerplates/rag_tutorials/rag_chain/README.md |
| D | 40 | `command:5DV-Commandz/software-engineering/dev-workflow/feature-dev.md` | 5DV-Commandz/software-engineering/dev-workflow/feature-dev.md |
| D | 40 | `command:5DV-Commandz/software-engineering/dev-workflow/shipwright-stacks.md` | 5DV-Commandz/software-engineering/dev-workflow/shipwright-stacks.md |
| D | 40 | `misc:pluginz-skrills` | 5DV-Misc/pluginz-skrills/_ORIGIN_README.md |
| D | 40 | `rule:ai-engineering/agent-development/agents.instructions.md` | 5DV-Rulez/ai-engineering/agent-development/agents.instructions.md |
| D | 40 | `rule:business-operations/enterprise-workflows/pcf-limitations.instructions.md` | 5DV-Rulez/business-operations/enterprise-workflows/pcf-limitations.instructions.md |
| D | 40 | `rule:business-operations/enterprise-workflows/pcf-power-pages.instructions.md` | 5DV-Rulez/business-operations/enterprise-workflows/pcf-power-pages.instructions.md |
| D | 40 | `rule:cloud-infrastructure/azure/azure-iot-edge-architecture.instructions.md` | 5DV-Rulez/cloud-infrastructure/azure/azure-iot-edge-architecture.instructions.md |
| D | 40 | `rule:cloud-infrastructure/azure/bicep-code-best-practices.instructions.md` | 5DV-Rulez/cloud-infrastructure/azure/bicep-code-best-practices.instructions.md |
| D | 40 | `rule:cloud-infrastructure/platform-engineering/generate-modern-terraform-code-for-azure.instructions.md` | 5DV-Rulez/cloud-infrastructure/platform-engineering/generate-modern-terraform-code-for-azure.instructions.md |
| D | 40 | `rule:productivity-knowledge/documentation/markdown-accessibility.instructions.md` | 5DV-Rulez/productivity-knowledge/documentation/markdown-accessibility.instructions.md |
| D | 40 | `rule:software-engineering/backend-api/quarkus.instructions.md` | 5DV-Rulez/software-engineering/backend-api/quarkus.instructions.md |
| D | 40 | `rule:software-engineering/code-quality/coding-style.md` | 5DV-Rulez/software-engineering/code-quality/coding-style.md |
| D | 40 | `rule:software-engineering/code-quality/naming.md` | 5DV-Rulez/software-engineering/code-quality/naming.md |
| D | 40 | `rule:software-engineering/desktop-tooling/pcf-tooling.instructions.md` | 5DV-Rulez/software-engineering/desktop-tooling/pcf-tooling.instructions.md |
| D | 40 | `rule:software-engineering/frontend-web/html-css-style-color-guide.instructions.md` | 5DV-Rulez/software-engineering/frontend-web/html-css-style-color-guide.instructions.md |
| D | 40 | `rule:software-engineering/languages/csharp-ja.instructions.md` | 5DV-Rulez/software-engineering/languages/csharp-ja.instructions.md |
| D | 40 | `rule:software-engineering/languages/csharp-ko.instructions.md` | 5DV-Rulez/software-engineering/languages/csharp-ko.instructions.md |
| D | 40 | `rule:software-engineering/languages/self-explanatory-code-commenting.instructions.md` | 5DV-Rulez/software-engineering/languages/self-explanatory-code-commenting.instructions.md |
| D | 40 | `rule:software-engineering/performance/performance.md` | 5DV-Rulez/software-engineering/performance/performance.md |
| D | 41 | `skill:business-operations/industry-solutions/knowledge-synthesis` | 5DV-Skillz/business-operations/industry-solutions/knowledge-synthesis/SKILL.md |
| D | 41 | `skill:creative-media/generative-media/nano-banana` | 5DV-Skillz/creative-media/generative-media/nano-banana/SKILL.md |
| D | 41 | `skill:productivity-knowledge/knowledge-research/coding-agent-user-rules` | 5DV-Skillz/productivity-knowledge/knowledge-research/coding-agent-user-rules/SKILL.md |
| D | 41 | `skill:productivity-knowledge/knowledge-research/mpn-research-assistant` | 5DV-Skillz/productivity-knowledge/knowledge-research/mpn-research-assistant/SKILL.md |
| D | 41 | `skill:productivity-knowledge/knowledge-research/openclaw-update` | 5DV-Skillz/productivity-knowledge/knowledge-research/openclaw-update/SKILL.md |
