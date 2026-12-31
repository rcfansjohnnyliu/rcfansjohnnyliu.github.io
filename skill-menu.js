/* One route per view keeps links, refresh and browser history usable offline. */
(() => {
'use strict';
const el=s=>document.querySelector(s);
const data=JSON.parse(el('#skill-data').textContent);
const {areas,items}=data, english=document.documentElement.lang==='en';
const t=(cn,en)=>english?en:cn;
const safe=s=>String(s??'').replace(/[&<>"']/g,k=>'&#'+k.charCodeAt(0)+';');
const list=el('#menu-view'), search=el('#skill-search'), crumbs=el('#trail'), heading=el('#menu-title');
const homeTitle=document.title;
const lang=el('#language'), counterpart=lang?.getAttribute('href');
const icons={
 mechanical:'M3 7l9-5 9 5v10l-9 5-9-5z M3 7l9 5 9-5 M12 12v10 M7.5 4.5l9 5v4',
 robot:'M4 20h15M7 20l1-4h7l1 4M9 16L5 9m7 7L9 9m1-4l6-2 2 4-8 2M4 7a3 3 0 1 0 6 0 3 3 0 1 0-6 0M18 6l2 2-2 2m2-2 2 2',
 pcb:'M3 3h18v18H3zM3 8h5v5h5v8M12 3v5h4M21 16h-4v-4M5 17h3M16 7v2h2V7z',
 research:'M9 2h6M10 2v7L4 19q-1 2 2 2h12q3 0 2-2L14 9V2M7 14h10M11 17h.1M14 18h.1',
 create:'M4 20l2-6L18 2l4 4L10 18zM15 5l4 4M6 14l4 4M13 21h8',
 office:'M5 2h10l5 5v15H5zM14 2v6h6M9 12h7M9 16h7',
 dev:'M7 6l-5 6 5 6M17 6l5 6-5 6M14 3l-4 18',
 tools:'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 17h6M17 14v6',
 hardware:'M6 6h12v12H6zM9 9h6v6H9zM9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3'
};
const arrow='<svg class="m-arrow" viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="m7 4 6 6-6 6"/></svg>';
const icon=id=>'<svg class="m-icon" aria-hidden="true" viewBox="0 0 24 24"><path d="'+icons[id]+'"/></svg>';
const rel=(id,text)=>'<a href="#'+safe(id)+'">'+safe(text)+'</a>';
const ext=(url,title)=>'<a target="_blank" rel="noopener" href="'+safe(url)+'">'+safe(title)+' ↗</a>';
const local=r=>window.localPacks?.[r.name];
const action=r=>local(r)||r.zip?t('下载工作流','Download'):r.archive?'下载原库':'获取方式';
function download(r){
 const l=local(r);
 if(l)return '<a class="get" href="dist/skills/'+safe(l.file)+'" download>'+action(r)+'</a>';
 if(r.zip)return '<button type="button" class="get" data-zip="'+r.id+'">'+action(r)+'</button>';
 if(r.guide)return '<a class="get" href="'+safe(r.guide)+'">去下载 ↗</a>';
 if(r.guideBody)return '<button type="button" class="get" data-zip="'+r.id+'" data-guide>下载指南</button>';
 return '';
}
function pageLink(k,v,i){
 return '<a class="m-option" href="#'+safe(k)+'">'+(i?icon(i):'')+'<span><strong>'+safe(v.title)+'</strong><small>'+safe(v.desc)+'</small></span>'+arrow+'</a>';
}
function item(r){
 return '<div class="m-line"><a class="m-choice" href="#'+r.id+'"><strong>'+safe(r.task)+'</strong><small>'+safe(r.benefit)+'</small></a>'+
  (download(r)||'<a class="m-how" href="#'+r.id+'">'+action(r)+arrow+'</a>')+'</div>';
}
const fold=x=>String(x).toLowerCase().normalize('NFKC').replace(/[\s·_\-，。、?？]/gu,'');
const idx=items.map(r=>[r,...[r.task+' '+r.title+' '+r.name+' '+(r.package||'')+' '+(r.tags||''),r.benefit+' '+r.input+' '+r.prompt,areas[r.area].title+' '+(areas[r.area].topics[r.topic]?.title||'')].map(fold)]);
const synonyms=[['照片','图片','相片'],['电机','马达'],['3d打印','打印机'],['采购','买元件','查价格','询价','报价'],['电路板','pcb','画板'],['论文','文献'],['尺寸','测量'],['建模','画零件','三维'],['简报','ppt','幻灯片'],['电路图','原理图'],['排错','排查','调试']];
function results(q){
 const terms=q.toLowerCase().trim().split(/\s+/).map(fold).filter(Boolean);
 return idx.map(([r,...fields])=>{
   let rank=0;
   for(const term of terms){
     const direct=fields.findIndex(s=>s.includes(term));
     if(direct!==-1){rank+=[10,5,2][direct];continue}
     const alias=synonyms.find(words=>words.includes(term));
     if(alias?.some(a=>fields.some(s=>s.includes(a)))){rank++;continue}
     return [r,0];
   }
   return [r,rank];
 }).filter(([,s])=>s>0).sort((a,b)=>b[1]-a[1]).map(([r])=>r);
}
let shown=[],limit=8;
function rows(reset=true){
 if(reset)limit=8;
 list.className='m-results';
 list.innerHTML=shown.slice(0,limit).map(item).join('')+
  (shown.length>limit?'<button id="m-more">'+t('再看几项','Show more')+'</button>':'')+
  (shown.length?'':'<p class="m-empty">'+t('没有找到。试试“孔距”“查价格”或“写论文”。','Try “CAD”, “motor” or “writing”.')+'</p>');
}
function detail(r){
 const full=!!local(r)||!!r.zip;
 const source=r.kind==='extension'?t('二次开发，基于 ','Extension of ')+r.name:r.credit;
 const example=r.prompt;
 const prompt='<div class="m-request"><div><h3>'+t('试着这样问','Try this request')+'</h3><button data-copy type="button">'+t('复制','Copy')+'</button></div><pre>'+safe(example)+'</pre></div>';
 const size=local(r)?.size||r.size;
 const demo=el('#workbench') && ['parametric-part-design','joint-actuator-sizing'].includes(r.id);
 const more=r.chart||r.evidence||r.sample||r.demo;
 const file=r.id==='parametric-part-design'?'cad':'drive';
 list.className='m-detail';
 list.innerHTML='<div class="m-download">'+download(r)+(size?'<small>ZIP · '+(size<1048576?Math.max(1,Math.round(size/1024))+' KB':(size/1048576).toFixed(1)+' MB')+'</small>':r.guideBody?'<small>任务指南 ZIP · 不含原工具</small>':'')+'</div>'+
  '<p class="m-benefit">'+safe(r.benefit)+'</p><div class="m-info"><div><h3>'+t('准备什么','What you need')+'</h3><p>'+safe(r.input)+'</p></div><div><h3>'+t('怎么使用','How to use it')+'</h3><p>'+safe(full?r.install:'把指南解压到所用助手的项目目录。'+r.access)+'</p>'+
  (r.archive?ext(r.archive,'下载原库 ZIP')+'　':'')+'<a href="'+t('workflows.html','workflows-en.html')+'#setup">'+t('查看安装步骤','Setup instructions')+'</a>　'+(r.link?ext(r.link,r.repo||t('查看源文件','Source files')):'')+(r.runtime?' '+ext(r.runtime,t('CAD 运行环境','CAD runtime')):'')+'</div></div>'+
  (demo?'<button data-mode-link="'+file+'">'+t('打开交互演示','Open live demo')+' →</button>':'')+prompt+
  (more?'<details><summary>'+t('查看示例结果和说明','Results and notes')+'</summary>'+(r.chart||'')+'<p>'+safe(r.sample||r.demo)+'</p><p>'+safe(r.evidence)+'</p></details>':'')+
  '<p class="m-foot">'+safe(r.title)+' · '+safe(source)+'<br><code>'+safe(r.name)+'</code>'+
  (r.localRepo&&!local(r)?'　'+ext(r.localRepo,'下载私有分类 ZIP'):'')+(r.url?'　'+ext(r.url,'私有图文页'):'')+(r.guide?'　'+ext(r.guide,t('个人作品页','Portfolio')):'')+
  (r.loco?'　'+ext('https://github.com/LocoWiki/LocoWiki/tree/646fad790c1a9e5990bd6a8ae722c7370ec9feff','LocoWiki'):'')+'</p>';
}
function segment(){
 try{return decodeURIComponent(location.hash.slice(1))}catch{return ''}
}
function render(q,focus=false){
 const key=segment(), r=items.find(s=>s.id===key);
 const a=key.split('/')[0], k=key.split('/')[1];
 const group=Object.hasOwn(areas,r?.area||a)?areas[r?.area||a]:null, topic=group&&Object.hasOwn(group.topics,r?.topic||k)?group.topics[r?.topic||k]:null;
 let trail=[rel('home',t('所有分类','Categories'))], title=t('你想做什么？','What do you want to do?');
 const demo=el('#workbench'),isDemo=!!demo&&!q&&['workbench','workbench/cad','workbench/drive'].includes(key);
 if(demo){
  demo.hidden=el('.fine').hidden=!isDemo;
  if(isDemo)window.showExample(k||sessionStorage.getItem('skillDemo')||'cad');
 }
 if(q){
  shown=results(q);title=t('搜索结果','Search results');rows();
  if(el('#workbench'))list.insertAdjacentHTML('beforeend','<p class="m-foot"><a href="catalog.html#search/'+encodeURIComponent(q)+'">'+t('在全部工具中搜索 →','Search the full catalog (中文) →')+'</a></p>');
 }else if(isDemo){
  title=t('交互演示','Interactive examples');list.innerHTML='';
 }else if(r){
  title=r.task;
  trail.push(rel(r.area,group.title));
  if(topic&&Object.keys(group.topics).length>1)trail.push(rel(r.area+'/'+r.topic,topic.title));
  detail(r);
 }else if(group){
  title=group.title;
  if(topic||Object.keys(group.topics).length<=1){
   if(topic&&Object.keys(group.topics).length>1){trail.push(rel(a,group.title));title=topic.title}
   shown=items.filter(x=>x.area===a&&(!topic||x.topic===k));
   rows();
  }else{
   list.className='m-topics';
   list.innerHTML=Object.entries(group.topics).map(([slot,sub])=>pageLink(a+'/'+slot,sub)).join('');
  }
 }else{
  trail=[];list.className='m-areas';
  list.innerHTML=Object.entries(areas).map(([id,v])=>pageLink(id,v,id)).join('');
 }
 crumbs.innerHTML=trail.join('<span aria-hidden="true">/</span>');crumbs.hidden=!trail.length;
 heading.textContent=title;
 document.title=trail.length?title+t(' · AI 工作流',' · AI Workflows'):homeTitle;
 if(lang)lang.href=counterpart+location.hash;
 el('#directory-extra').hidden=!!trail.length;
 if(focus){window.scrollTo({top:0,behavior:'instant'});heading.focus({preventScroll:true})}
}
el('#workbench')?.addEventListener('click',e=>{
 const mode=e.target.closest('[data-mode]')?.dataset.mode;
 if(!mode)return;
 const hash='#workbench/'+mode;
 history.replaceState(null,'',hash);
 if(lang)lang.href=counterpart+hash;
});
let returnTo='';
function go(){
 const key=segment();const q=key.startsWith('search/')?key.slice(7):'';
 search.value=q;render(q,true);
}
search.oninput=()=>{
 const q=search.value.trim();
 if(q){
  if(!segment().startsWith('search/')){returnTo=location.hash;history.pushState(null,'','#search/'+encodeURIComponent(q))}
  else history.replaceState(null,'','#search/'+encodeURIComponent(q));
  render(q);
 }else{history.replaceState(null,'',returnTo||'#home');render('')}
};
search.onkeydown=e=>{if(e.key==='Escape'){e.preventDefault();search.value='';search.oninput()}};
function notice(text){const n=el('#m-status');n.textContent=text;clearTimeout(n.timer);n.timer=setTimeout(()=>n.textContent='',4200)}
list.addEventListener('click',async e=>{
 const b=e.target.closest('button');if(!b)return;
 if(b.id==='m-more'){const start=limit;limit+=8;rows(false);list.querySelectorAll('.m-choice')[start]?.focus()}
 if(b.dataset.modeLink){sessionStorage.setItem('skillDemo',b.dataset.modeLink);location.hash='workbench/'+b.dataset.modeLink}
 if(b.hasAttribute('data-copy')){
  const p=list.querySelector('pre');
  try{await navigator.clipboard.writeText(p.textContent);notice(t('示例已复制','Copied'))}
  catch{const s=getSelection();s.selectAllChildren(p);notice(t('已选中，请手动复制','Selected. Copy the text to continue.'))}
 }
 if(b.dataset.zip){
  const r=items.find(x=>x.id===b.dataset.zip);
  const guide=b.hasAttribute("data-guide");
  const url=URL.createObjectURL(new Blob([Uint8Array.from(atob(guide?r.guideBody:r.zip),c=>c.charCodeAt(0))],{type:'application/zip'}));
  const a=document.createElement('a');a.href=url;a.download=(guide?r.guideName:r.package)+'.zip';document.body.appendChild(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),30000);
  notice(guide?'下载的是任务指南，原工具请在详情中查看。':t('请按所用助手的说明解压到项目目录。','Unzip into your assistant’s project directory.'));
 }
});
window.addEventListener('hashchange',go);
if(location.hash)go();else render('');
})();
