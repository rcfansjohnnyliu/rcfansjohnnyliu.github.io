'use strict';
const one = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const en = document.documentElement.lang === 'en';
const t = (cn, eng) => en ? eng : cn;
const canvas = one('#plate-preview, .viewer canvas'), ctx = canvas.getContext('2d');
const ink = '#233950', blue = '#174eeb', tau = Math.PI * 2;
const preview = one('.wf-example');
let previewWidth = 80;
let mode = 'cad', topView = false, w, h, small;
const value = id => Number(one('#'+id).value);
const gradient = (a,b,colors) => {
  let paint = ctx.createLinearGradient(...a,...b);
  colors.forEach((c,i)=>paint.addColorStop(i/(colors.length-1),c));
  return paint;
};
function line(points,color=ink,width=1,fill=false) {
  ctx.beginPath();
  points.forEach(([x,y],i)=> i ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
  if(fill) {ctx.closePath();ctx.fillStyle=color;ctx.fill()}
  else {ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
}
function textAt(s,x,y,align='left',color=ink,size=small?11:13){
  ctx.fillStyle=color;ctx.textAlign=align;ctx.textBaseline='middle';
  ctx.font='500 '+size+'px Consolas, "Microsoft YaHei", monospace';
  ctx.fillText(s,x,y);
}
function report(name,number,note,warn=false) {
  const box=one('.computed');
  box.dataset.warning=warn;
  ['span','strong','p'].forEach((tag,i)=>box.querySelector(tag).textContent=[name,number,note][i]);
  canvas.setAttribute('aria-label',[one('#'+mode+' h2').textContent,name,number,note].join(' · '));
}

// Orthographic projection of an extruded rectangle with five circular cuts.
function plate(){
  const width=preview?previewWidth:value('width'), bore=preview?22:value('bore');
  const a=width/2,b=25,z=10;
  const c=topView?1:.823, s=topView?0:Math.sqrt(1-c*c);
  const k=topView?1:.59, tilt=Math.sqrt(1-k*k);
  // Keep a fixed camera between the two widths in the overview.
  const frameWidth=preview?100:width;
  const scale=Math.min((w-(small?50:142))/(c*frameWidth+s*b*2),(h-(small?85:102))/((s*frameWidth+c*b*2)*k+tilt*z));
  const mid=[w*.5,h*.475];
  const project=(x,y,depth=0)=>[mid[0]+scale*(c*x-s*y),mid[1]+scale*((s*x+c*y)*k+(depth-z/2)*tilt)];
  const surface=d=>[project(-a,-b,d),project(a,-b,d),project(a,b,d),project(-a,b,d)];
  const [A,B,C,D]=surface(0),[,E,F,G]=surface(z);
  const finish=gradient([0,0],[w,h],['#d7dee6','#f0f3f7','#dbe3eb']);
  ctx.fillStyle=finish;ctx.fillRect(0,0,w,h);
  for(let x=w/2%24;x<w;x+=24)for(let y=h/2%24;y<h;y+=24){
    ctx.fillStyle='#46648630';ctx.fillRect(x,y,1.15,1.15);
  }
  ctx.save();
  ctx.shadowColor='#0e263d55';ctx.shadowBlur=scale*5;ctx.shadowOffsetY=scale*2;
  line(surface(z),'#838e99',1,true);
  ctx.shadowBlur=scale*1.1;ctx.shadowOffsetY=scale*.52;
  line(surface(z),'#788798',1,true);
  ctx.restore();
  if(!topView){
    line([D,C,F,G],gradient(D,C,['#76808a','#98a3af','#66727f','#454f5d','#737d88']),1,true);
    line([C,B,E,F],gradient(C,B,['#343e4a','#697482','#414d5a','#263340']),1,true);
    line([D,G,F,E,B],'#27384799',1);
    line([C,F],'#dee8f0',1.3);
  }
  ctx.save();
  line([A,B,C,D],gradient(D,B,['#c4ccd4','#f7f9fb','#c2cbd4','#9daab7','#e8edf1','#b0bbc6']),1,true);
  ctx.clip();
  // Deterministic machining grain in the plane of the workpiece.
  let seed=415;
  const rand=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296);
  for(let i=0;i<2450;i++){
    const x=(rand()*2.4-1.4)*a,y=(rand()*2-1)*b;
    line([project(x,y),project(x+rand()*a*1.1,y)],rand()>.5?'#ffffff23':'#13232d13',.12+rand()*.43);
  }
  ctx.restore();
  line([A,B,C,D,A],'#677481',1);
  line([D,C,B],'#fff',1.7);
  if(!topView)line([C,F],'#ffffff7f',.7);
  const holes=[[0,0,bore/2],...[-1,1].flatMap(i=>[-1,1].map(j=>[i*(a-8),j*(b-8),3]))];
  for(const [x,y,r] of holes){
    const [u,v]=project(x,y), rx=scale*r, ry=rx*k;
    const ring=(dy,paint)=>{ctx.beginPath();ctx.ellipse(u,v+dy,rx,ry,0,0,tau);ctx.fillStyle=paint;ctx.fill()};
    ctx.save();
    ring(0,gradient([u-rx,v],[u+rx,v],['#111d2b','#718293','#36404d','#1c2632','#566472','#273543']));
    ctx.clip();
    ring(scale*z*tilt,topView?'#bac6d2':gradient([u,v],[u,v+ry],['#475463','#a3afbb']));
    ctx.restore();
    ctx.beginPath();ctx.ellipse(u,v,rx,ry,0,0,tau);
    ctx.lineWidth=1.65;
    ctx.strokeStyle=gradient([u,v-ry],[u,v+ry],['#3a495a','#ffffff','#eff4f8']);
    ctx.stroke();
  }
  function dim(from,to,shift,label){
    function offset(p){return [p[0]+shift[0],p[1]+shift[1]]}
    const x=offset(from),y=offset(to);
    line([from,x,y,to],'#315d9d',.9);
    for (const [u,v] of [x,y])line([[u-3,v+4],[u+3,v-4]],blue,1.4);
    ctx.save();ctx.translate((x[0]+y[0])/2,(x[1]+y[1])/2);
    ctx.rotate(Math.atan2(y[1]-x[1],y[0]-x[0]));
    ctx.fillStyle='#e8edf3';ctx.fillRect(-23,-10,46,20);
    textAt(label,0,1,'center','#133f82',small?11:14);ctx.restore();
  }
  dim(G,F,topView?[0,20]:[-scale*.75,small?18:26],width+'.0');
  if(!small)dim(F,E,[topView?37:34,topView?0:18],'50.0');
  function callout(start,end,label,side){
    const x=end[0],y=end[1];
    line([start,[x-side*(small?12:22),y],[x,y]],'#214d8f');
    ctx.beginPath();ctx.arc(...start,2,0,tau);ctx.fillStyle=blue;ctx.fill();
    textAt(label,x+side*3,y,side===1?'left':'right','#133f82');
  }
  callout([mid[0]+scale*bore*.36,mid[1]-scale*(z*tilt/2+bore*k*.35)],[w-(small?45:82),topView?16:small?19:35],'Ø'+bore,1);
  callout(project(8-a,8-b),[small?61:94,small?19:35],'4× Ø6',-1);
  if(!small){
    const o=[45,h-56];
    for(const [x,y,l,color] of [[c,s*k,'X','#a33626'],[-s,c*k,'Y','#14714b'],[0,-tilt,'Z','#174eeb']]){
      if(x||y){line([o,[o[0]+x*27,o[1]+y*27]],color,1.5);textAt(l,o[0]+x*40,o[1]+y*40,'center',color,11)}
    }
  }
  if(preview){
    const spacing=width-16;
    one('#bolt-spacing').textContent=spacing+' mm';
    canvas.setAttribute('aria-label',t('安装板宽 '+width+' 毫米，横向孔距 '+spacing+' 毫米',
      'Plate width '+width+' mm, bolt centres '+spacing+' mm apart'));
    return;
  }
  const volume=(width*50-Math.PI*(bore*bore/4+36))*10;
  report(t('净体积','Net volume'),volume.toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1})+' mm³',
    width+' × 50 × 10 mm   ·   '+t('5 个通孔','5 through holes'));
}

// Same continuous envelope and two duty points as the offline sizing example.
function dutyPoints(ratio,load){
  return [[100,3],[200,4]].map(([speed,torque])=>{
    const rpm=speed*ratio,nm=torque*load/(ratio*.9);
    const limit=rpm<=1200?1-rpm/6000:.8-(rpm-1200)/3000;
    return {rpm,nm,limit,margin:limit-nm};
  });
}
function drive(){
  const ratio=value('gear'), load=value('load')/100;
  const X=rpm=>44+rpm/2400*(w-68),Y=nm=>h-36-nm/2.2*(h-84);
  const motor=[[0,1,2],[1200,.8,1.6],[2400,.4,.9]];
  ctx.fillStyle='#f8fafd';ctx.fillRect(0,0,w,h);
  textAt('N·m',10,25);textAt('rpm',w-15,h-9,'right');
  for(let n=0;n<=2;n+=.5){
    line([[X(0),Y(n)],[X(2400),Y(n)]],'#ccd5e2');textAt(n.toFixed(1),X(0)-9,Y(n),'right');
  }
  for(let n=0;n<=2400;n+=600){
    line([[X(n),Y(0)],[X(n),Y(2.1)]],'#d3dce9');textAt(n,X(n),Y(0)+14,'center');
  }
  const curves=motor.map(([x,y])=>[X(x),Y(y)]);
  line([...curves,[X(2400),Y(0)],[X(0),Y(0)]],'#1651ef10',1,true);
  line(curves,blue,2);
  ctx.setLineDash([6,4]);line(motor.map(([x,,y])=>[X(x),Y(y)]),'#64748b',1.8);ctx.setLineDash([]);
  const legend=(label,color,x)=>{line([[x,25],[x+18,25]],color,2);textAt(label,x+23,25,'left',color)};
  legend(t('连续','Continuous'),blue,58);legend(t('峰值','Peak'),'#53647b',small?160:213);
  const points=dutyPoints(ratio,load);
  points.forEach(({rpm,nm,limit},i)=>{
    const x=X(rpm),y=Y(nm), color=nm>limit?'#aa370c':'#0b514a';
    line([[x,Y(limit)],[x,y]],color,1.5);
    ctx.beginPath();ctx.arc(x,y,5,0,tau);ctx.fillStyle=color;ctx.fill();
    ctx.lineWidth=1.5;ctx.strokeStyle='white';ctx.stroke();
    textAt('P'+(i+1),x+8,y-11,'left',color);
  });
  const worst=points[0].margin<points[1].margin?0:1;
  const p=points[worst];
  report(t('最小连续扭矩余量','Minimum continuous margin'),p.margin.toFixed(3)+' N·m',
    'P'+(worst+1)+'  ·  '+p.rpm+' rpm  ·  '+(p.margin<0?t('超过连续值','Above rating'):t('连续范围内','Within rating')),p.margin<0);
}
function draw(){
  const d=Math.min(3,Math.max(2,devicePixelRatio));
  w=canvas.clientWidth;h=canvas.clientHeight;small=w<530;
  if(!w||!h)return;
  canvas.width=w*d;canvas.height=h*d;ctx.scale(d,d);
  mode==='cad'?plate():drive();
}
function refresh(){
  all('input[type=range]').forEach(el=>el.previousElementSibling.value=el.value+el.dataset.unit);
  one('#pose').setAttribute('aria-pressed',topView);
  one('#pose').textContent=topView?t('轴测图','Isometric'):t('俯视图','Top view');
  draw();
}
function select(id){
  mode=id;
  if(!one('#workbench').hidden)sessionStorage.setItem('skillDemo',id);
  all('[data-mode]').forEach(btn=>{
    const active=btn.dataset.mode===id;
    btn.setAttribute('aria-pressed',active);
    one('#'+btn.dataset.mode).hidden=!active;
  });
  one('#pose').hidden=id!=='cad';
  refresh();
}
if(preview){
  const choices = all('[data-width]');
  choices.forEach(b=>b.addEventListener('click',()=>{
    previewWidth=Number(b.dataset.width);
    choices.forEach(option=>option.setAttribute('aria-pressed',option===b));
    draw();
  }));
  draw();
} else {
  all('[data-mode]').forEach(b=>b.onclick=()=>select(b.dataset.mode));
  all('input[type=range]').forEach(el=>el.oninput=refresh);
  one('#pose').onclick=()=>{topView=!topView;refresh()};
  one('#reset').onclick=()=>{
    all('#'+mode+' input').forEach(el=>el.value=el.defaultValue);
    if(mode==='cad')topView=false;
    refresh();
  };
  window.showExample=id=>select(id==='drive'?'drive':'cad');
}
new ResizeObserver(draw).observe(canvas);
