'use strict';

const one = (q, root = document) => root.querySelector(q);
const all = (q, root = document) => Array.from(root.querySelectorAll(q));
const nav = all('nav a');
const sections = nav.map(link => one(link.hash));
const language = one('#language');
const otherEdition = language.href;
const steps = all('article[id], .decision[id]');

// Normal fragment links keep the full story available, even with JS disabled.
function markChapter() {
  const line = Math.min(170, innerHeight * .26);
  const atEnd = scrollY + innerHeight >= document.documentElement.scrollHeight - 3;
  const current = atEnd ? sections.at(-1) :
    sections.filter(s => s.getBoundingClientRect().top <= line).at(-1) || sections[0];
  for (const link of nav) {
    if (link.hash === '#' + current.id) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
  const reading = steps.find(step => {
    const rect = step.getBoundingClientRect();
    return rect.top <= line && rect.bottom > line;
  });
  language.href = otherEdition + (scrollY < 70 ? '' : '#' + (reading || current).id);
}
let pending = false;
function scheduleUpdate() {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => {
    markChapter();
    pending = false;
  });
}
for (const event of ['scroll', 'resize', 'pageshow', 'hashchange']) {
  window.addEventListener(event, scheduleUpdate, {passive:true});
}
markChapter();

for (const gallery of all('.compare')) {
  const controls = one('.switch', gallery);
  const buttons = all('button', controls);
  const photos = all('figure', gallery);
  controls.hidden = false;
  one('.shots', gallery).setAttribute('aria-live', 'polite');
  buttons.forEach((button, i) => button.addEventListener('click', () => {
    if (i === 0) delete gallery.dataset.mode;
    else gallery.dataset.mode = 'solo';
    photos.forEach((photo, n) => { photo.hidden = i > 0 && i !== n + 1; });
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    scheduleUpdate();
  }));
}

const viewer = one('dialog');
let current = 0;
let views;
function show(i) {
  current = (i + views.length) % views.length;
  const img = one('img', views[current]);
  one('dialog img').src = img.src;
  one('dialog img').alt = img.alt;
  one('dialog span').textContent = img.alt;
}
if (viewer.showModal) {
  for (const link of all('figure a, .face')) {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const group = link.closest('.gallery') || link.closest('.shots');
      views = group && all('a', group).length > 1 ? all('a', group) : all('figure a, .face');
      show(views.indexOf(link));
      viewer.showModal();
    });
  }
  one('#close').onclick = () => viewer.close();
  one('#prev').onclick = () => show(current - 1);
  one('#next').onclick = () => show(current + 1);
  viewer.addEventListener('click', event => { if (event.target === viewer) viewer.close(); });
  viewer.addEventListener('keydown', event => {
    if (event.key === 'ArrowRight') show(current + 1);
    if (event.key === 'ArrowLeft') show(current - 1);
  });
}
