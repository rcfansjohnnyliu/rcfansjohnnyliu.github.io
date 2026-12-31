const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)];
const phone=$('#phone'),canvas=$('#robot'),pads=all('.pad'),joints=all('.shadow');
const D=Math.PI/180,cos=Math.cos;
const prefsKey='brief-to-ui.demo.1';
let night=false,view=35,dead=.06,pace=1,online=true,stopped=false,autoplay=false;
let angle=35,renderer=null,lastTime=0,lastFrame='',frameRequested=false,sequence=0;
let cmd=[0,0,0,0],act=[0,0,0,0],phase=[0,0],keys=new Set(),pointers=new Map(),sheet=null,prev=null;
const bind={KeyA:[0,-1],KeyD:[0,1],KeyW:[1,1],KeyS:[1,-1],ArrowLeft:[2,-1],ArrowRight:[2,1],ArrowUp:[3,1],ArrowDown:[3,-1]};
const icons=(q,id)=>$(q+' use').setAttribute('href','#'+id);
const put=(q,v)=>{const el=$(q);if(el.textContent!==v)el.textContent=v};
function size(){document.documentElement.style.setProperty('--zoom',Math.min(1.25,(innerHeight-36)/898,(innerWidth-32)/426))}
size();addEventListener('resize',size);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const fmt=(v,k=1)=>Math.abs(v)<.5*10**-k?(0).toFixed(k):(v<0?'−':'')+Math.abs(v).toFixed(k);
function prefs(){
  document.body.classList.toggle('night',night);
  icons('#dark',night?'sun':'moon');
  $('#dark').setAttribute('aria-label',night?'切换到浅色外观':'切换到深色外观');
  $('#night').setAttribute('aria-checked',String(night));
  $('meta[name="theme-color"]').content=night?'#111e31':'#e2efff';
  for(const b of all('[data-angle]'))b.setAttribute('aria-pressed',String(+b.dataset.angle===view));
  for(const b of all('[data-pace]'))b.setAttribute('aria-pressed',String(+b.dataset.pace===pace));
  $('#dead').value=Math.round(dead*100);put('#zone',$('#dead').value+'%');
  icons('#view',view?'cube':'front');
  $('#view').setAttribute('aria-label',view?'切换到正视':'切换到前斜视');
  canvas.setAttribute('aria-label',view?'机器人前斜视':'机器人正视');
  try{localStorage.setItem(prefsKey,JSON.stringify({night,view,dead}))}catch{}
  wake();
}
try{
 let o=JSON.parse(localStorage.getItem(prefsKey));
 if(o){night=o.night===true;view=o.view===0?0:35;dead=typeof o.dead==='number'?clamp(o.dead,0,.2):.06}
}catch{}
angle=view;
$('#dark').onclick=$('#night').onclick=()=>{night=!night;prefs()};
$('#dead').oninput=e=>{dead=e.target.value/100;prefs()};
$('#reset').onclick=()=>{night=false;view=35;dead=.06;pace=1;prefs()};
$('#view').onclick=$('#touchModel').onclick=()=>{view=35-view;prefs()};
for(const b of all('[data-angle]'))b.onclick=()=>{view=+b.dataset.angle;prefs()};
for(const b of all('[data-pace]'))b.onclick=()=>{pace=+b.dataset.pace;prefs()};

function ui(){
 phone.classList.toggle('stopped',stopped);phone.classList.toggle('lost',!online);
 $('#offline').hidden=online;$('#wire').setAttribute('aria-checked',String(online));
 put('#link',online?'模拟在线':'模拟离线');put('#mode',!online?'状态未知':stopped?'已急停':autoplay?'动作演示':'自平衡');
 icons('#brake',stopped?'lock':'stop');put('#brake span',stopped?'解锁':'急停');
 $('#brake').setAttribute('aria-label',stopped?'解除模拟急停':'模拟急停');
 $('#demo').disabled=!online||stopped;$('#demo').classList.toggle('play',autoplay);
 icons('#demo',autoplay?'pause':'play');put('#demo span',autoplay?'结束':'演示');
 $('#demo').setAttribute('aria-label',autoplay?'结束动作演示':'播放动作演示');
 $('#banner').hidden=!online||!stopped;put('#banner','已急停 · 控制锁定');
 for(const b of all('[data-pace]'))b.disabled=stopped||!online;
 for(const p of pads){p.setAttribute('aria-disabled',String(!online||stopped));p.tabIndex=online&&!stopped?0:-1}
 wake();
}
function release(hard=false){
 autoplay=false;keys.clear();pointers.clear();cmd.fill(0);
 if(hard)act.fill(0);ui();
}
function connect(on){release(true);online=on;ui()}
$('#wire').onclick=()=>connect(!online);$('.connect').onclick=()=>connect(true);
function brake(){
 if(stopped){dialog('unlock');return}
 stopped=true;release(true);
}
$('#brake').onclick=brake;
$('#demo').onclick=()=>{
 if(autoplay){release();return}
 release();autoplay=true;sequence=0;ui();
};
function go(tab){
 if(tab==='prefs'||!autoplay)release(true);
 phone.dataset.tab=tab;
 for(const b of all('nav button'))b.setAttribute('aria-pressed',String(b.dataset.tab===tab));
 $('#showcase').hidden=$('#readings').hidden=tab==='prefs';
 $('#controls').hidden=tab!=='drive';$('#telemetry').hidden=tab!=='status';$('#settings').hidden=tab!=='prefs';
 wake();
}
for(const b of all('nav button'))b.onclick=()=>go(b.dataset.tab);
function dialog(id){
 release(true);sheet=id;prev=document.activeElement;
 const unlock=id==='unlock';
 put('#sheetTitle',unlock?'解除急停？':'B-M1  ·  R38');
 $('#copy').innerHTML=unlock?'<p>解除后恢复静止，摇杆保持居中。之前的动作不会继续。</p>':
   '<p>当前使用模拟器。'+(online?'模拟电量 82%，链路质量 98%。':'连接已断开，设备状态未知。')+'</p>'+
   '<p><b>左摇杆</b>　上下调整高度，左右控制转向。<br><b>右摇杆</b>　上下前进或后退，左右控制侧倾。</p>'+
   '<p>松手回中。点模型切换视角，点演示看完整动作。机身高度按髋轴距地面估算。</p>'+
   '<p>电脑可用 WASD 和方向键，按空格急停。界面使用外观渲染帧近似显示姿态，读数均为模拟值。</p><a href="https://rcfansjohnnyliu.github.io/library.html#brief-to-ui">查看简绘 UI 技能 ↗</a>';
 put('#confirm',unlock?'解除并保持静止':'知道了');
 $('#veil').hidden=false;$('.body').inert=true;$('#bottom').inert=true;$('#close').focus();
}
function closeSheet(){
 $('#veil').hidden=true;$('.body').inert=false;$('#bottom').inert=false;sheet=null;
 if(prev)prev.focus({preventScroll:true})
}
$('#guide').onclick=$('#device').onclick=$('#power').onclick=()=>dialog('guide');
$('#close').onclick=closeSheet;$('#veil').onclick=e=>{if(e.target.id==='veil')closeSheet()};
$('#confirm').onclick=()=>{if(sheet==='unlock'){stopped=false;release(true)}closeSheet()};

function driveCmd(){
 if(autoplay)return;
 cmd.fill(0);
 for(const code of keys){const [i,v]=bind[code];cmd[i]+=v}
 for(const {i,x,y} of pointers.values()){cmd[2*i]=x;cmd[2*i+1]=y}
 for(const i of [0,2]){
   const mag=Math.max(1,Math.hypot(cmd[i],cmd[i+1]));cmd[i]/=mag;cmd[i+1]/=mag;
 }
 wake();
}
function padMove(e,p){
 const entry=pointers.get(e.pointerId);if(!entry)return;
 const rect=p.getBoundingClientRect();
 let x=(e.clientX-rect.left-rect.width/2)/(.30*rect.width),y=(rect.top+rect.height/2-e.clientY)/(.30*rect.width);
 let len=Math.hypot(x,y),scale=(!len||len<=dead)?0:Math.min(1,(len-dead)/(1-dead))/len;
 entry.x=x*scale;entry.y=y*scale;driveCmd()
}
for(const [i,p] of pads.entries()){
 p.querySelector('.tip').innerHTML=[180,270,0,90].map(a=>'<svg aria-hidden="true" style="transform:rotate('+a+'deg)"><use href="#down"/></svg>').join('');
 p.onpointerdown=e=>{
    if(e.button!==0||stopped||!online||Array.from(pointers.values()).some(a=>a.i===i))return;
    if(autoplay)release();
    e.preventDefault();p.setPointerCapture(e.pointerId);pointers.set(e.pointerId,{i});padMove(e,p);
 };
 p.onpointermove=e=>padMove(e,p);
 p.onpointercancel=p.onlostpointercapture=p.onpointerup=e=>{if(pointers.delete(e.pointerId))driveCmd()};
 p.oncontextmenu=e=>e.preventDefault()
}
addEventListener('keydown',e=>{
 if(e.ctrlKey||e.metaKey||e.altKey)return;
 if(sheet){
   if(e.code==='Escape')closeSheet();
   if(e.code==='Tab'){e.preventDefault();(document.activeElement===$('#close')?$('#confirm'):$('#close')).focus()}
   return;
 }
 if(e.code==='Space'&&e.target.tagName!=='INPUT'){
   e.preventDefault();if(!stopped&&!e.repeat)brake();return;
 }
 if(!(e.code in bind)||!online||stopped||phone.dataset.tab!=='drive')return;
 e.preventDefault();if(e.repeat)return;
 if(autoplay)release();keys.add(e.code);driveCmd()
});
addEventListener('keyup',e=>{if(keys.delete(e.code))driveCmd()});
addEventListener('blur',()=>release(true));document.addEventListener('visibilitychange',()=>{if(document.hidden)release(true)});

const stages=[[0,0,0,0,0],[1,0,.63,0,0],[2.6,0,-.9,0,0],[4,0,0,0,.72],[6,.74,0,.28,.72],[7,.74,0,.28,.72],[9,-.8,0,-.28,.65],[10.5,0,0,0,.45],[11.6,0,0,0,-.35],[13,0,0,0,0]];
function runDemo(t){
 if(t>=13){release();return}
 let j=1;while(stages[j][0]<t)j++;
 let a=stages[j-1],b=stages[j],f=(1-cos(Math.PI*(t-a[0])/(b[0]-a[0])))/2;
 for(let i=0;i<4;i++)cmd[i]=a[i+1]+(b[i+1]-a[i+1])*f
}
function wake(){if(!frameRequested){frameRequested=true;requestAnimationFrame(tick)}}
function tick(time){
 frameRequested=false;
 const dt=lastTime?clamp((time-lastTime)*.001,0,.065):.016;lastTime=time;
 if(autoplay){sequence+=dt;runDemo(sequence)}
 const damp=1-Math.exp(-dt*15);
 for(let i=0;i<4;i++)act[i]=Math.abs(cmd[i]-act[i])<.0008?cmd[i]:act[i]+(cmd[i]-act[i])*damp;
 for(let i=0;i<2;i++){
   const x=act[i*2],y=act[i*2+1];
   pads[i].classList.toggle('active',Math.hypot(x,y)>.01);
   pads[i].querySelector('.cap').style.transform='translate('+(76*x)+'%,'+(-76*y)+'%)';
 }
 const [turn,lift,bank,drive]=act;
 const v=drive*[.8,1.8,2.8][pace],yaw=turn*[32,56,80][pace],pitch=-drive*4.4;
 const q=100+lift*(lift>0?9:22),diff=clamp(6*turn+9*bank,-11,11);
 const vr=25*v-.041*yaw,vl=25*v+.041*yaw;
 // Slow only the visual wheel phase to avoid aliasing at high rpm.
 phase[0]=(phase[0]+vr*dt*.18)%(Math.PI*2);phase[1]=(phase[1]+vl*dt*.18)%(Math.PI*2);
 const R=leg(clamp(q-diff,76,110)),L=leg(clamp(q+diff,76,110));
 const roll=(L.d-R.d)*.305;
 const val=(q,x)=>put(q,online?x:'—');
 put('#readings div:first-child span',!online||Math.abs(v)<.005?'车速':v>0?'前进':'后退');
 put('#readings div:last-child span',!online||Math.abs(yaw)<.5?'转向':yaw>0?'右转':'左转');
 val('#speed',fmt(Math.abs(v),2));val('#height',String(Math.round((R.d+L.d)/2+40)));val('#yaw',fmt(Math.abs(yaw),0));
 val('#pitch',fmt(pitch)+'°');val('#roll',fmt(roll)+'°');
 for(const [id,l,r] of [['L',L,vl],['R',R,vr]]){
   val('#knee'+id,fmt(l.q)+'°');val('#rpm'+id,fmt(r*30/Math.PI,0));
   val('#hip'+id,fmt(l.hip)+'°')
 }
 angle=view;
 const key=[angle,R.q,L.q,pitch,...phase].map(n=>n.toFixed(4)).join('/');
 if(online&&renderer&&lastFrame!==key){
   const hits=renderer({R,L,roll,pitch},angle);
   hits.forEach(([x,y],i)=>{joints[i].style.left=x+'%';joints[i].style.top=y+'%'});
   lastFrame=key;
 }
 if(autoplay||act.some((x,i)=>x!==cmd[i])||vl||vr)wake();
 else lastTime=0;
}

// Display-only approximations for the example telemetry.
function leg(q){
 const t=q-100;
 return {q,d:118.7+.87*t-.0045*t*t,hip:40.7-.48*t};
}
const ctx=canvas.getContext('2d');
const loaded=new Map();
let desired,current;
function paint(frame){
 if(frame!==desired)return;
 ctx.clearRect(0,0,496,496);
 ctx.drawImage(loaded.get(frame),0,0);
 current=frame;
 frame.contact.forEach(([x,y],i)=>{
   joints[i].style.left=x+'%';joints[i].style.top=y+'%';
 });
}
function show(frame){
 desired=frame;
 if(current===frame)return;
 if(!loaded.has(frame)){
   const im=new Image();
   im.onload=()=>paint(frame);
   loaded.set(frame,im);
   im.src='data:image/webp;base64,'+frame.img;
 }
 const im=loaded.get(frame);
 if(im.complete && im.naturalWidth)paint(frame);
}
const buckets=new Map();
for(const f of poses){
 const k=[f.a,f.q,f.d,f.p].join('/');
 if(!buckets.has(k))buckets.set(k,[]);
 buckets.get(k).push(f);
}
renderer=(state,az)=>{
 const q=(state.R.q+state.L.q)/2,delta=(state.L.q-state.R.q)/2;
 let best,score=Infinity;
 for(const group of buckets.values()){
   const f=group[0];
   if(f.a!==az)continue;
   const dist=(f.q-q)**2+1.3*(f.d-delta)**2+1.3*(f.p-state.pitch)**2;
   if(dist<score){score=dist;best=group}
 }
 const count=best.length;
 const index=((Math.round(phase[0]*12/Math.PI)%count)+count)%count;
 show(best[index]);
 return current?current.contact:best[index].contact;
};
prefs();ui();
