// Supabase stand-in that keeps what's saved in localStorage, so a test can reload the app and see it again.
(function(){
const SESS={user:{id:'u1',email:'darren@test'},access_token:'tok'};
const K='__kqdb';const load=()=>{try{return JSON.parse(localStorage.getItem(K)||'{}')}catch(e){return {}}};const save=db=>{try{localStorage.setItem(K,JSON.stringify(db))}catch(e){}};
window.__kqdbWrites=0;
function B(t){const st={t,op:'select',single:false,f:{},rows:null};const b={};
 ['select','neq','in','gte','lte','lt','gt','order','limit','range','is','or','filter','not','contains'].forEach(m=>b[m]=function(){return b});
 b.eq=function(c,v){st.f[c]=v;return b};b.match=function(o){Object.assign(st.f,o||{});return b};
 b.maybeSingle=function(){st.single=true;return b};b.single=b.maybeSingle;
 ['upsert','insert','update'].forEach(m=>b[m]=function(r){st.op=m;st.rows=r;return b});b.delete=function(){st.op='delete';return b};
 b.then=function(res,rej){let data=null;const db=load();const tb=db[t]=db[t]||[];
  const hit=r=>Object.entries(st.f).every(([c,v])=>r[c]===v);
  if(st.op==='upsert'||st.op==='insert'){[].concat(st.rows||[]).forEach(r=>{const i=tb.findIndex(x=>x.user_id===r.user_id&&x.kind===r.kind&&x.key===r.key&&x.id===r.id);if(i>=0)tb[i]={...tb[i],...r};else tb.push(r)});save(db);window.__kqdbWrites++}
  else if(st.op==='update'){tb.forEach((r,i)=>{if(hit(r))tb[i]={...r,...st.rows}});save(db);window.__kqdbWrites++}
  else if(st.op==='delete'){db[t]=tb.filter(r=>!hit(r));save(db)}
  else if(t==='profiles')data=st.single?{id:'u1',data:window.__PROFILE}:[{id:'u1',data:window.__PROFILE}];
  else if(t==='admins')data=null;
  else{let rows=(t==='entries'?(window.__ENTRIES||[]):[]).concat(tb).filter(hit);data=st.single?(rows[rows.length-1]||null):rows}
  return Promise.resolve({data,error:null}).then(res,rej)};return b}
window.supabase={createClient(){return {auth:{getSession:async()=>({data:{session:SESS}}),getUser:async()=>({data:{user:SESS.user}}),onAuthStateChange(){return {data:{subscription:{unsubscribe(){}}}}},signOut:async()=>({})},
 from:B,rpc:async()=>({data:[],error:null}),channel(){const c={on(){return c},subscribe(){return c}};return c},removeChannel(){},
 storage:{from(){return {upload:async()=>({data:{path:'x'},error:null}),getPublicUrl:()=>({data:{publicUrl:''}}),createSignedUrl:async()=>({data:{signedUrl:''}})}}}}}};
})();
