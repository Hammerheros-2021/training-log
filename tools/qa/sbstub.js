(function(){
const SESS={user:{id:'u1',email:'darren@test'},access_token:'tok'};
function B(t){const st={t,op:'select',single:false};const b={};
 ['select','eq','neq','in','gte','lte','lt','gt','order','limit','range','match','is','or','filter','not','contains'].forEach(m=>b[m]=function(){return b});
 b.maybeSingle=function(){st.single=true;return b};b.single=b.maybeSingle;
 ['upsert','insert','update','delete'].forEach(m=>b[m]=function(){st.op=m;return b});
 b.then=function(res,rej){let data=null;
  if(st.op!=='select')data=null;
  else if(t==='profiles')data=st.single?{id:'u1',data:window.__PROFILE}:[{id:'u1',data:window.__PROFILE}];
  else if(t==='admins')data=null;
  else if(t==='entries')data=window.__ENTRIES||[];
  else data=st.single?null:[];
  return Promise.resolve({data,error:null}).then(res,rej)};return b}
window.supabase={createClient(){return {auth:{getSession:async()=>({data:{session:SESS}}),getUser:async()=>({data:{user:SESS.user}}),onAuthStateChange(){return {data:{subscription:{unsubscribe(){}}}}},signOut:async()=>({})},
 from:B,rpc:async()=>({data:[],error:null}),channel(){const c={on(){return c},subscribe(){return c}};return c},removeChannel(){},
 storage:{from(){return {upload:async()=>({data:{path:'x'},error:null}),getPublicUrl:()=>({data:{publicUrl:''}}),createSignedUrl:async()=>({data:{signedUrl:''}})}}}}}};
})();
