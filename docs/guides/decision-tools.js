const fmt=n=>n.toLocaleString('en-US',{maximumFractionDigits:2});
const rate=(a,b)=>fmt(100*a/b)+'%';
const check=(ok,msg='Check the counts. A subset cannot exceed its total.')=>{if(!ok)throw Error(msg)};
const denom=(...ns)=>check(ns.every(n=>n>0),'Enter a positive value for the denominator.');
function calculate(i,[a,b,c,d]){
 switch(i){
 case 1:denom(a,b);return a===b?'Rank unchanged':fmt(Math.abs(a-b))+' places '+(a>b?'gained':'lost');
 case 2:denom(a,b);check(c<=1,'Use 1 for available or 0 for unavailable.');return (c?'Available':'Unavailable — hold order')+' · '+(b===a?'same price':rate(Math.abs(b-a),a)+(b<a?' cheaper':' higher'));
 case 3:denom(a);check(c<=b&&b<=a);return rate(b,a)+' shipping complaints · '+rate(c,a)+' mention shipping damage';
 case 4:denom(a,b,c,d);return 'Per kg · A '+fmt(a*1000/b)+' · B '+fmt(c*1000/d)+' · '+(a*d===c*b?'equal unit prices':a*d<c*b?'A costs less':'B costs less');
 case 5:denom(a,b);check(b<=a);return fmt(a-b)+' additional versions · '+fmt(a/b)+' ads per creative group';
 case 6:denom(b,d);return 'Shares/hour · A '+fmt(a/b)+' · B '+fmt(c/d);
 case 7:check(b+c<=a);return fmt(a-b-c)+' questions still need an owner';
 case 8:denom(a);check(c<=b&&b<=a);return fmt(b-c)+' websites to verify · '+fmt(a-b)+' missing · '+rate(c,a)+' verified';
 case 9:check(b+c<=a);return fmt(a-b-c)+' openings to investigate · '+fmt(c)+' confirmed';
 case 10:denom(a,b);check(b<=a);return fmt(a-b)+' repeat reports · '+rate(b,a)+' kept in a one-link digest';
 case 11:denom(b);check(c<=a&&c<=b);return rate(c,b)+' repeat authors today · '+fmt(b-c)+' newly observed';
 case 12:check(b+c<=a);return fmt(a-b-c)+' profiles remain for manual review';
 case 13:denom(b,d);return 'Comments/post · recent '+fmt(a/b)+' · prior '+fmt(c/d);
 case 14:denom(a,c);return 'Instagram '+rate(b-a,a)+' · TikTok '+rate(d-c,c)+' growth';
 case 15:check(c<=a&&c<=b);return fmt(b-c)+' newly observed · '+fmt(a-c)+' missing from later search';
 case 16:return 'Median '+fmt([a,b,c].sort((x,y)=>x-y)[1])+' views · mean '+fmt((a+b+c)/3);
 case 17:case 19:denom(c);return b<a?'Counter decreased — verify source':fmt((b-a)/c)+(i===17?' plays/hour':' replies/hour');
 case 18:denom(a);check(b<=a);return fmt(a-b)+' non-reposts · '+rate(a-b,a)+' of sample';
 case 20:check(b+c+d<=a);return fmt(b)+' to retry · '+fmt(a-b-c-d)+' readable sites without a listed contact';
 case 21:denom(a);check(b<=a);return rate(b,a)+' from one video · '+fmt(a-b)+' views across other videos';
 case 22:denom(b,d);return 'Views/video · Shorts '+fmt(a/b)+' · long '+fmt(c/d);
 }
}
for(const form of document.forms){
 const inputs=[...form.querySelectorAll('input')],i=Number(form.dataset.id),out=form.querySelector('output'),save=form.querySelector('button[type=button]');
 function update(){
  try{
   check(inputs.every(x=>x.value!==''&&x.validity.valid),'Fill every field with a valid non-negative number.');
   out.value=calculate(i,inputs.map(x=>x.valueAsNumber)); save.disabled=false;
  }catch(err){out.value=err.message;save.disabled=true}
 }
 form.oninput=update;form.onsubmit=e=>e.preventDefault();form.onreset=()=>setTimeout(update,0);
 save.onclick=()=>{
  update();if(save.disabled)return;
  const quote=v=>'"'+String(v).replaceAll('"','""')+'"';
  const lines=[['Measure','Value'],...inputs.map(x=>[x.name,x.valueAsNumber]),['Result',out.value]];
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob(['\uFEFF'+lines.map(line=>line.map(quote).join(',')).join('\r\n')],{type:'text/csv'}));
  a.download=form.id+'-review.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
 };update();
}
