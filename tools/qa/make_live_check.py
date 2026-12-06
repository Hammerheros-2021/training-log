J="\n".join(l for l in open('screen_checks.js').read().split("\n") if not l.startswith('//')).strip()
assert J.startswith('(()=>{') and J.endswith('})()'),J[:30]
body=J[len('(()=>{'):-len('})()')]
tpl=open('live_tpl.js').read()
open('live_check.js','w').write(tpl.replace('/*CHECKS*/',body))
