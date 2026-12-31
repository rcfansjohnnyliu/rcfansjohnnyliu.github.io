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
