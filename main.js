'use strict';

const one = (q, root = document) => root.querySelector(q);
const all = q => Array.from(document.querySelectorAll(q));
const zh = document.documentElement.lang.startsWith('zh');

// Each figure is also a link to the corresponding project.
const figures = all('.figure');
let current = 0;
one('.arrows').hidden = false;
for (const arrow of all('[data-direction]')) {
  arrow.addEventListener('click', () => {
    figures[current].hidden = true;
    current = (current + Number(arrow.dataset.direction) + figures.length) % figures.length;
    const slide = figures[current];
    slide.hidden = false;
    one('.label').textContent = slide.dataset.title;
    one('.label').href = one('.model', slide).getAttribute('href');
    one('.concept').textContent = slide.dataset.kind;
    one('.count').textContent = [current + 1, figures.length].map(n => String(n).padStart(2, '0')).join(' / ');
  });
}

const filters = all('[data-filter]');
const entries = all('[data-group]');
function filter(group) {
  for (const button of filters) {
    button.setAttribute('aria-pressed', String(button.dataset.filter === group));
  }
  for (const entry of entries) entry.hidden = group !== 'all' && entry.dataset.group !== group;
  one('.earlier').hidden = !one('.row:not([hidden])');
}
one('.filters').hidden = false;
for (const button of filters) {
  button.addEventListener('click', () => filter(button.dataset.filter));
}

const dialog = one('dialog');
const projects = all('.project');
const language = one('#language');
const otherPage = language.getAttribute('href');
let active;
let opener;
function syncPage() {
  const target = document.getElementById(location.hash.slice(1));
  language.href = otherPage + (target ? location.hash : '');
  if (target?.classList.contains('row')) {
    if (target.hidden) filter('all');
    target.open = true;
  }
  if (!dialog.showModal || target === active) return;
  if (active) {
    active.append(one('article', dialog));
    if (dialog.open) dialog.close();
    active = null;
    // Restore focus before another project can be selected.
    if (opener?.isConnected) opener.focus({preventScroll: true});
    opener = null;
  }
  if (!projects.includes(target)) return;
  active = target;
  dialog.append(one('article', active));
  dialog.setAttribute('aria-labelledby', active.id + '-heading');
  dialog.showModal();
  dialog.scrollTop = 0;
}
function showProject(project, trigger) {
  opener = trigger;
  history.pushState({ detail: true }, '', '#' + project.id);
  syncPage();
}
function closeProject() {
  if (history.state?.detail) {
    history.back();
  } else {
    history.replaceState(null, '', '#projects');
    syncPage();
    one('#projects').scrollIntoView();
  }
}
if (dialog.showModal) {
  for (const project of projects) {
    const trigger = one('summary', project);
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.addEventListener('click', event => {
      event.preventDefault();
      showProject(project, trigger);
    });
  }
  for (const link of all('.model, .study, .caption .label')) {
    link.addEventListener('click', event => {
      if (!link.getAttribute('href').startsWith('#') || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      showProject(one(link.hash), link);
    });
  }
  one('.close').addEventListener('click', closeProject);
  dialog.addEventListener('cancel', event => {
    event.preventDefault();
    closeProject();
  });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) closeProject();
  });
}
window.addEventListener('hashchange', syncPage);
syncPage();

if (navigator.clipboard?.writeText) {
  const copy = one('#copy');
  const status = one('.contact [role="status"]');
  let timer;
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    const address = one('.contact a');
    try {
      await navigator.clipboard.writeText(address.textContent);
      status.textContent = zh ? '已复制' : 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(address);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = zh ? '邮箱已选中，请复制' : 'Address selected for copying';
    }
    clearTimeout(timer);
    timer = setTimeout(() => { status.textContent = ''; }, 3500);
  });
}
