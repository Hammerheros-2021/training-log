(function(){const t=new Date();const m=new Date(t.getFullYear(),t.getMonth(),t.getDate()-63);const p=n=>String(n).padStart(2,'0');const k=d=>d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate());
const mon=new Date(m);mon.setDate(m.getDate()-((m.getDay()+6)%7));
window.__PROFILE={plan:{start:k(mon),firstDay:k(m)},useGuide:true,about:'Darren, 40, farmer and GAA player',answers:{sex:'male',age:40,weight:85,mainGoal:'Get fitter'},sex:'male'};window.__ENTRIES=[];})();
