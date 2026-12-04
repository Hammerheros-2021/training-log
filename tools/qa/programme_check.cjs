// Quality check: does every strength session in the Keel plan make sense when done step by step?
// Run: node tools/qa/programme_check.cjs   (exit code 1 if anything fails)
const fs=require('fs');const src=fs.readFileSync(__dirname+'/../../p3/app.js','utf8');
const grab=(name)=>{const i=src.indexOf('let '+name+'=[');let d=0,j=src.indexOf('[',i);for(let k=j;k<src.length;k++){if(src[k]==='[')d++;else if(src[k]===']'){d--;if(!d)return eval(src.slice(j,k+1))}}};
const STRENGTH=grab('STRENGTH'),PHN=['Foundation','Build','Specific','Pitch-ready'];
const dose=s=>{const m=String(s||'').match(/^\s*(\d+)\s*[×x]\s*([^·@]+?)\s*(?:[·@]\s*(.+))?$/);return m?{sets:+m[1],reps:m[2].trim(),load:(m[3]||'').trim()}:null};
const out=[];let fails=0;const bad=(p,msg)=>{fails++;out.push(`FAIL  ${PHN[p]}: ${msg}`)},note=(p,msg)=>out.push(`note  ${PHN[p]}: ${msg}`);
for(let p=0;p<4;p++){const groups={};
  STRENGTH.forEach(e=>{const nm=Array.isArray(e.nm)?e.nm[p]:e.nm;const d=dose(e.d[p]);
    if(!d){bad(p,`${e.tag} ${nm}: can't read "${e.d[p]}" as sets × reps`);return}
    const m=String(e.tag).match(/^([A-Z])(\d)$/);if(m)(groups[m[1]]=groups[m[1]]||[]).push({tag:e.tag,nm,sets:d.sets});
    const timed=/\d\s*(s|sec|min)\b/i.test(d.reps),side=/(\/|each)\s*(side|leg|arm)/i.test(d.reps);
    if(timed&&side)note(p,`${e.tag} ${nm}: timed each side, player must run both sides then rest`);
    if(/each\b/i.test(d.reps)&&!side)note(p,`${e.tag} ${nm}: "${d.reps}" says "each" without side/leg, check the wording`);
    const bw=!/kg|DB|dumbbell|KB|bar/i.test(d.load+' '+(e.cue||''))&&!/deadlift|squat|press|row/i.test(nm);if(bw)note(p,`${e.tag} ${nm}: no weight, player should say Bodyweight`);
  });
  Object.entries(groups).forEach(([g,l])=>{if(l.length<2)return;const s=l.map(x=>x.sets);if(new Set(s).size>1)note(p,`CHECK superset ${g}: ${l.map(x=>x.tag+' '+x.sets+' sets').join(', ')}. The player does the extra round on its own and says so; decide if the plan should match.`)});
}
console.log(out.join('\n')||'All good');console.log(`\n${fails} fail(s)`);process.exit(fails?1:0);
