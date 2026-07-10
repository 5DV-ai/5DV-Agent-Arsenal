// reverses the 2026-07-02 skillz reorg. Run: node undo-reorg.js
const fs=require('fs'),p=require('path');
const m=require('./reorg-manifest.json').moves;
for(const x of m.slice().reverse()){fs.mkdirSync(p.dirname(x.from),{recursive:true});fs.renameSync(x.to,x.from);}
console.log('undone', m.length);