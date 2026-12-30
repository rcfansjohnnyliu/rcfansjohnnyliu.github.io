'use strict';

const one = q => document.querySelector(q);
const all = q => [...document.querySelectorAll(q)];
const tabs = all('nav a');
const language = one('#language');
const alt = language.getAttribute('href');
const context = one('#context');
const original = context.textContent;
const zh = document.documentElement.lang.startsWith('zh');
const notes = zh ? {
  parallel:'舵机并联　/　从五杆屈伸、轮端闭合到前置视觉',
  servo:'舵机串联　/　从单腿支撑、深蹲避让到外壳承力',
  motor:'全电机串联　/　从单腿占位、整机试配到单轮对照'
} : {
  parallel:'Parallel servos  /  Five-bar motion, loop closure and a forward-facing camera',
  servo:'Serial servos  /  Single-leg support, deep folds and load-bearing shells',
  motor:'Serial motors  /  A mirrored leg, assembly fit and a single-wheel trial'
};

function selectRoute() {
  const hash = location.hash;
  const route = tabs.slice(1).some(tab => tab.hash === hash) ? hash.slice(1) : 'all';
  for (const tab of tabs) {
    if (tab.hash === '#' + route) tab.setAttribute('aria-current','true');
    else tab.removeAttribute('aria-current');
  }
  for (const item of all('.entry')) item.hidden = route !== 'all' && item.dataset.route !== route;
  context.textContent = route === 'all' ? original : notes[route];
  language.href = alt + (tabs.some(tab => tab.hash === hash) ? hash : '');
  if (hash === '#all' || route !== 'all') {
    window.scrollTo(0, one('.lead').offsetTop + one('.lead').offsetHeight);
  } else if (hash && document.getElementById(hash.slice(1))) {
    document.getElementById(hash.slice(1)).scrollIntoView();
  }
}
for (const a of [...tabs,one('.go'),one('#again')]) {
  a.addEventListener('click',event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (a.hash !== location.hash) history.pushState(null,'',a.hash);
    selectRoute();
  });
}
window.addEventListener('hashchange',selectRoute);
selectRoute();
if (tabs.some(tab => tab.hash === location.hash)) window.addEventListener('load',selectRoute,{once:true});

const viewer = one('dialog');
let current = 0;
let views;
function show(i) {
  current = (i + views.length) % views.length;
  const img = views[current].querySelector('img');
  one('dialog img').src = img.src;
  one('dialog img').alt = img.alt;
  one('dialog span').textContent = img.alt;
}
if (viewer.showModal) {
  for (const link of all('figure a')) {
    link.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      views = all('figure a').filter(a => a.getClientRects().length);
      show(views.indexOf(link));
      viewer.showModal();
    });
  }
  one('#close').onclick = () => viewer.close();
  one('#prev').onclick = () => show(current - 1);
  one('#next').onclick = () => show(current + 1);
  viewer.addEventListener('click',e => { if(e.target === viewer) viewer.close(); });
  viewer.addEventListener('keydown',e => {
    if (e.key === 'ArrowRight') show(current + 1);
    if (e.key === 'ArrowLeft') show(current - 1);
  });
}
