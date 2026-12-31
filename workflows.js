'use strict';
(() => {
  const field = document.getElementById('assistant');
  const button = document.getElementById('copy-location');
  const docs = document.getElementById('docs');
  const result = document.getElementById('copy-result');
  const english = document.documentElement.lang === 'en';
  const sync = () => {
    const option = field.selectedOptions[0];
    docs.href = option.dataset.doc;
    docs.textContent = option.textContent + (english ? ' documentation' : ' 官方说明') + ' ↗';
    result.textContent = '';
  };
  field.addEventListener('change',sync);
  window.addEventListener('pageshow',sync);
  button.addEventListener('click',async () => {
    const path = field.value;
    try {
      await navigator.clipboard.writeText(path);
      if (path === field.value) result.textContent = english ? 'Path copied' : '已复制项目路径';
    } catch {
      window.prompt(english ? 'Copy this project path' : '请复制这个项目路径',path);
    }
  });
})();

// Keep one active example and preserve each example's inputs between visits.
(() => {
  const tabs=all('[data-demo]'), panels=all('.wf-panel');
  const figure=one('.wf-example');
  const language=one('#language'), other=language.getAttribute('href');
  let active=0;
  function renderRobot(){
    const load=Number(one('[data-robot][aria-pressed=true]').dataset.robot)/100;
    const points=dutyPoints(6,load);
    all('.duty').forEach((row,i)=>{
      const usage=points[i].nm/points[i].limit;
      row.querySelector('b').textContent=Math.round(usage*100)+'%';
      row.querySelector('i').style.width=usage*80+'%';
      row.dataset.warn=usage>1;
    });
    const worst=Math.min(...points.map(x=>x.margin));
    const out=one('#demo-robot output');
    out.dataset.warn=worst<0;
    out.textContent=(worst<0?t('超出 ','Over '):t('余量 ','Spare '))+Math.abs(worst).toFixed(3)+' N·m';
  }
  function research(){
    const flat=one('[data-research=flat]').getAttribute('aria-pressed')==='true';
    const score=flat?92:78;
    const terrain=one('.terrain'), out=one('#demo-research output');
    terrain.dataset.warn=out.dataset.warn=!flat;
    terrain.querySelector('td:last-child').textContent=flat?t('平地','Flat'):t('坡道','Slope');
    one('#repeat-score').textContent=score+'%';
    out.textContent=flat?t('低 2 个百分点','2 pp lower'):t('地形不同，暂不比较','Terrain differs');
  }

  // A top-layer routing example. Only the straight parallel section is measured.
  const pcb = one('#pcb-preview');
  function board(){
    const W=pcb.clientWidth, H=pcb.clientHeight;
    if(!W || !H)return;
    const clearance=Number(one('[data-pcb][aria-pressed=true]').dataset.pcb);
    const pass=clearance>=0.20;
    const signal=pass?'#79f5cf':'#ff9d83';
    const d=Math.min(3,Math.max(2,devicePixelRatio));
    pcb.width=W*d;pcb.height=H*d;
    const c=pcb.getContext('2d');
    c.scale(d,d);
    c.fillStyle='#113934';c.fillRect(0,0,W,H);
    const scale=W/600;
    c.save();
    c.translate(W/2,H/2);c.scale(scale,scale);
    const path=(pts,col,width)=>{
      c.strokeStyle=col;c.lineWidth=width;c.beginPath();
      pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.stroke();
    };
    const rect=(x,y,w,h,color,r=2)=>{
      c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill();
    };
    const circle=(x,y,r,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,Math.PI*2);c.fill()};
    const via=(x,y,r)=>{
      circle(x,y,r+3,'#0a262b');circle(x,y,r,'#dfab53');
      circle(x,y,r*.56,'#ffda85');circle(x,y,r*.47,'#092529');
    };
    c.lineJoin='round';c.lineCap='round';
    for(let x=-300;x<=300;x+=15)for(let y=-270;y<=270;y+=15)rect(x,y,1.4,1.4,'#98c5c257',0);
    const trace=(points,color,width)=>{
      path(points,'#092a28',width+7);
      path(points,color,width);
    };
    // Masked copper, vias and silkscreen around U1 and J1.
    for(const dir of [-1,1]){
      for(let i=0;i<4;i++){
        const y=dir*(75+i*28);
        const a=-180+i*34;
        trace([[-320,y],[a,y],[a+88,y+88*dir],[320,y+88*dir]],'#225953',10);
        via(205-i*42,y+88*dir,7);
      }
      for(let i=0;i<3;i++){
        const x=139+22*i;
        trace([[x,dir*104],[x-28,dir*132],[x-28,dir*150]],'#265f55',7);
        via(x,dir*104,7);
      }
      trace([[-233,dir*84],[-176,dir*84],[-143,dir*117],[-109,dir*117]],'#ce7c4b',10);
      via(-109,dir*117,10);
      trace([[243,dir*111],[295,dir*163],[316,dir*163]],'#256155',12);
      via(243,dir*111,14);
    }
    rect(-319,-143,83,286,'#0b2427',5);
    rect(-318,-138,78,276,'#344345',4);
    rect(-319,-132,73,264,'#202c30',4);

    path([[-193,-132],[-186,-132],[-186,-94]],'#dce7d3',2);
    path([[-193,132],[-186,132],[-186,94]],'#dce7d3',2);
    path([[277,139],[211,139],[211,83]],'#e3ecda',2);
    path([[277,-139],[211,-139],[211,-83]],'#e3ecda',2);
    const copper=14, gap=clearance*92;
    for(const dir of [-1,1]){
      const y=(gap+copper)*.5;
      const pts=[[-223,42*dir],[-152,42*dir],[-110-y,y*dir],[110+y,y*dir],[152,42*dir],[243,42*dir]];
      trace(pts,'#e39550',copper);
      path(pts,'#ffbe7040',copper-4);
      via(243,42*dir,22);
      for(const pin of [42,84,126]){
        rect(-239,dir*pin-12,47,24,'#142d2a');
        rect(-237,dir*pin-10,43,20,'#e8b565');
        rect(-242,dir*pin-6,21,12,'#a7b8bb');
      }
    }
    c.font='600 19px Consolas,monospace';
    c.fillStyle='#e0e8d9';c.textAlign='center';
    c.fillText('U1',-272,-93);c.fillText('J1',247,7);
    for(const dir of [-1,1]){
      const y=dir*gap/2;
      path([[-42,y],[42,y]],'#101e28',4.75);
      path([[-42,y],[42,y]],signal,2.6);
      for(const [col,width] of [['#102229',5], [signal,2.6]]){
        path([[0,y+dir*2],[0,dir*68]],col,width);
        path([[-5,y+dir*9],[0,y+dir*2],[5,y+dir*9]],col,width);
      }
    }
    c.restore();
    const size=Math.max(12,Math.min(W*.03,20));
    const label=clearance.toFixed(2)+' mm';
    c.font='600 '+size+'px Consolas,monospace';
    const span=c.measureText(label).width+size*1.6;
    const cy=H/2-scale*66-size*.95;
    rect(W/2-span/2,cy-size,span,2*size,'#082728',6);
    c.fillStyle=signal;c.textAlign='center';c.textBaseline='middle';c.fillText(label,W/2,cy);
    const out=one('#demo-pcb output');
    out.textContent=pass?t('间距合格','Clear'):t('间距不足','Too close');
    out.dataset.warn=!pass;
    pcb.setAttribute('aria-label',t('两条走线间距为 ','Trace clearance ')+label+t('，要求至少 0.20 mm。',', minimum 0.20 mm.'));
  }
  new ResizeObserver(board).observe(pcb);

  function controller(){
    const drive=one('[data-ui=drive]').getAttribute('aria-pressed')==='true';
    const img=one('#demo-ui img');
    img.src='demos/brief-to-ui/'+(drive?'drive':'status')+'.jpg';
    img.alt=drive?t('双摇杆操控页','Twin-stick controller'):t('转弯时的关节与轮速','Joint and wheel readings while turning');
    one('#demo-ui p').textContent=drive?t('用双摇杆控制升降、转向和行驶，松手回中。','Steer, adjust height and drive with two sticks. Release to center.'):t('正视机器人，比较右转时两条腿的膝角与轮速。','Compare knee angles and wheel speeds in a right turn.');
    one('#demo-ui output').textContent=t('模拟数据','Simulation');
  }
  const update=[draw,renderRobot,board,research,controller];
  function selectExample(index,remember=true){
    const previous=active;
    active=(index+tabs.length)%tabs.length;
    const tab=tabs[active];
    tabs.forEach((b,i)=>{
      b.setAttribute('aria-pressed',i===active);
      panels[i].hidden=i!==active;
    });
    update[active]();
    const panel=panels[active];
    if(remember && previous!==active && panel.animate && matchMedia('(prefers-reduced-motion: no-preference)').matches){
      const offset=index>previous?12:-12;
      panel.animate([{transform:'translateX('+offset+'px)',opacity:.72},{transform:'none',opacity:1}],
                    {duration:165,easing:'ease-out'});
    }
    const tag='#example-'+tab.dataset.demo;
    if(remember)history.replaceState({...history.state,example:active},'',tag);
    language.href=other+tag;
    one('#demo-status').textContent=tab.textContent+' · '+panels[active].querySelector('.wf-subject span').textContent;
  }
  tabs.forEach((b,i)=>b.addEventListener('click',()=>selectExample(i)));
  all('.wf-example [data-direction]').forEach(b=>b.onclick=()=>selectExample(active+Number(b.dataset.direction)));
  panels.slice(1).forEach((panel,i)=>{
    const opts=panel.querySelectorAll('.wf-values button');
    opts.forEach(btn=>btn.onclick=()=>{
      opts.forEach(choice=>choice.setAttribute('aria-pressed',choice===btn));
      update[i+1]();
    });
  });
  figure.addEventListener('keydown',e=>{
    if(e.altKey||e.metaKey||e.ctrlKey||e.shiftKey)return;
    if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;
    e.preventDefault();
    selectExample(({ArrowLeft:active-1,ArrowRight:active+1,Home:0,End:tabs.length-1})[e.key]);
    if(!e.target.closest('.arrows'))tabs[active].focus({preventScroll:true});
  });
  let start;
  figure.addEventListener('pointerdown',e=>{
    start=e.isPrimary && e.target.closest('.wf-viewport') && !e.target.closest('a') ? [e.clientX,e.clientY] : null;
    if(start)figure.setPointerCapture(e.pointerId);
  });
  figure.addEventListener('pointercancel',()=>{start=null});
  figure.addEventListener('pointerup',e=>{
    if(!start)return;
    const dx=e.clientX-start[0],dy=e.clientY-start[1];
    start=null;
    if(Math.abs(dx)>40 && Math.abs(dx)>1.7*Math.abs(dy))selectExample(active+(dx<0?1:-1));
  });
  function restore(){
    const i=tabs.findIndex(b=>location.hash==='#example-'+b.dataset.demo);
    selectExample(i>=0?i:history.state?.example||0,false);
  }
  window.addEventListener('hashchange',restore);
  window.addEventListener('pageshow',restore);
  restore();
})();
