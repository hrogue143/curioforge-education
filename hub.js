(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const program = $('program');
  const shuffle = $('surprise');
  const cards = [...document.querySelectorAll('.game')].map(link => ({
    link, programs: link.dataset.for.split(' '), path: link.getAttribute('href'),
    programPicker: link.dataset.programPicker === 'true'
  }));
  const layerRoutes = {ps: 'photoshop', ai: 'illustrator', id: 'indesign'};
  let matches = [];
  const prefs = ['newtab', 'contrast', 'still'];
  const key = 'curioforge.home.preferences.v1';
  function applySettings() {
    document.body.classList.toggle('contrast', $('contrast').checked);
    document.body.classList.toggle('still', $('still').checked);
    const openNew = $('newtab').checked;
    for (const {link} of cards) {
      if (openNew) {
        link.target = '_blank';
        link.rel = 'noopener';
        link.setAttribute('title', 'Opens in a new tab');
      } else {
        link.removeAttribute('target');
        link.removeAttribute('rel');
        link.removeAttribute('title');
      }
    }
  }
  function storageNotice() {
    document.querySelector('.storage-note').textContent = 'This browser has blocked saved preferences. Changes will apply until you leave this page.';
  }
  try {
    const saved = JSON.parse(localStorage.getItem(key) || '{}');
    for (const id of prefs) $(id).checked = saved?.[id] === true;
  } catch { storageNotice(); }
  applySettings();
  $('settings').addEventListener('change', () => {
    applySettings();
    try { localStorage.setItem(key, JSON.stringify(Object.fromEntries(prefs.map(id=>[id,$(id).checked])))); }
    catch { storageNotice(); }
  });

  function showGames(filter) {
    if (![...program.options].some(option => option.value === filter)) filter = 'all';
    const all = filter === 'all';
    program.value = filter;
    program.parentElement.classList.toggle('active',!all);
    matches = [];
    for (const {link,programs,path,programPicker} of cards) {
      const show = all || programs.includes(filter);
      link.hidden = !show;
      if (!show) continue;
      matches.push(link);
      let route = path;
      if (!all && !programPicker) {
        route += '?program=' + filter;
        if (path.endsWith('/layer-logic.html')) route += '#ll-' + layerRoutes[filter];
      }
      link.setAttribute('href',route);
    }
    const label = program.selectedOptions[0].text;
    $('status').textContent = matches.length + (matches.length === 1 ? ' game' : ' games') + ' available for ' + label;
    shuffle.hidden = matches.length < 2;
  }
  function readFilter() {
    const query = new URLSearchParams(location.search);
    const hash = new URLSearchParams(location.hash.slice(1));
    return hash.get('program') || query.get('program') || 'all';
  }
  showGames(readFilter());
  program.addEventListener('change',() => {
    const filter = program.value;
    showGames(filter);
    const url = new URL(location.href);
    url.hash = '';
    if (filter === 'all') url.searchParams.delete('program');
    else url.searchParams.set('program', filter);
    try { history.replaceState(null,'',url); }
    catch { location.hash = 'program=' + filter; }
  });
  window.addEventListener('popstate',()=>showGames(readFilter()));
  window.addEventListener('pageshow',event => {
    if (event.persisted) showGames(readFilter());
  });
  shuffle.addEventListener('click', () => {
    if (!matches.length) return;
    matches[Math.floor(Math.random()*matches.length)].click();
  });
  for (const id of ['guide','settings']) {
    const trigger = $(id+'-button');
    const dialog = $(id);
    trigger.addEventListener('click', () => {
      dialog.showModal();
      dialog.scrollTop = 0;
    });
    dialog.querySelector('[data-close]').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click',event => {
      if (event.target !== dialog) return;
      const box = dialog.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
    });
    dialog.addEventListener('close',()=>trigger.focus({preventScroll:true}));
  }
})();
