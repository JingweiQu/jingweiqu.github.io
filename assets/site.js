(() => {
  const zh = document.documentElement.lang === 'zh-CN';
  const pick = (cn, en) => zh ? cn : en;
  const $ = s => document.querySelector(s);
  const $$ = s => Array.from(document.querySelectorAll(s));
  const nav = $('#primary'), menu = $('.menu'), lang = $('.language');
  function setOpen(open) {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open',open);
  }
  menu.addEventListener('click', () => {
    setOpen(!nav.classList.contains('open'));
    if (nav.classList.contains('open')) nav.querySelector('a').focus({preventScroll:true});
  });
  document.addEventListener('click', e => { if (!menu.contains(e.target)) setOpen(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) {
      setOpen(false);
      menu.focus();
    }
  });
  document.addEventListener('focusin', e => { if (!e.target.closest('.mast')) setOpen(false); });
  $('[data-top]').addEventListener('click',e=>{
    e.preventDefault();
    window.scrollTo({top:0,behavior:'instant'});
    try { history.replaceState(null,'',location.href.split('#')[0]); } catch {}
    $('.brand').focus({preventScroll:true});
  });
  // Keep the reading position on the equivalent page, including direct links to papers.
  const alternate=lang.getAttribute('href');
  function switchTarget(){
    const top=$('.mast').getBoundingClientRect().bottom;
    const targets=$$('main [id]').filter(e=>/^(paper-|patent-|section-|figure-|year-|patents$|papers$|news$|join$|highlights$|service$|review$|membership$)/.test(e.id)||e.matches('.panel'));
    let current='';
    if (window.scrollY>30) {
      const explicit = location.hash && document.getElementById(location.hash.slice(1));
      if(explicit && explicit.getClientRects().length && explicit.getBoundingClientRect().top>=top-15 && explicit.getBoundingClientRect().top<innerHeight-20) {
        current=explicit.id;
      } else if($('#service') && (window.scrollY+innerHeight >= document.documentElement.scrollHeight-3)){
        current='service';
      } else {
        for (let el of targets) {
          const rect=el.getBoundingClientRect();
          if(rect.height && rect.top<=top+innerHeight*.28) current=el.id;
        }
      }
    }
    const type=$('[data-filter][aria-pressed="true"]')?.dataset.filter;
    const params=new URLSearchParams();
    if(type && type!=='all') params.set('type',type);
    if(search && search.value.trim()) params.set('q',search.value.trim());
    const options=params.toString() ? '?'+params.toString() : '';
    lang.href=alternate+options+(current ? '#'+current : '');
  }
  lang.addEventListener('click', switchTarget);
  lang.addEventListener('focus',switchTarget);
  lang.addEventListener('pointerenter',switchTarget);
  const search=$('#search');
  if(search){
    const query = new URLSearchParams(location.search);
    const initial = query.get('type');
    if(query.has('q')) search.value=query.get('q');
    let kind=['journal','conference'].includes(initial) ? initial : 'all';
    const items=$$('.pub'), tabs=$$('[data-filter]');
    const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/\s+/g,' ').trim();
    const index=items.map(p=>normalize(p.innerText+' '+p.dataset.authors+' '+p.id.replace('paper-','').replaceAll('-',' ')));
    function filter(){
      const q=normalize(search.value).split(' ');
      tabs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===kind)));
      let shown=0;
      items.forEach((p,i)=>{
        p.hidden=!(kind==='all'||p.dataset.kind.split(' ').includes(kind))||!q.every(word=>index[i].includes(word));
        if(!p.hidden)shown++;
      });
      $$('.year').forEach(y=>{
        y.hidden=!y.querySelector('.pub:not([hidden])');
        $('.years [href="#'+y.id+'"]').hidden=y.hidden;
      });
      $('.years').hidden=!shown;
      $('#result').textContent=shown===items.length?'':shown?pick('找到 '+shown+' 篇论文',shown+' matching '+(shown===1?'paper':'papers')):pick('没有符合条件的论文。','No matching papers.');
      $('#reset').hidden=shown!==0;
    }
    search.addEventListener('input',filter);
    tabs.forEach(b=>b.addEventListener('click',()=>{kind=b.dataset.filter;filter();}));
    $('#reset').addEventListener('click',()=>{search.value='';kind='all';filter();search.focus();});
    filter();
    window.addEventListener('pageshow',filter);
  }
  const dialog=$('#lightbox');
  if(typeof dialog.showModal==='function'){
    const full=dialog.querySelector('img');
    $$('[data-zoom]').forEach(a=>a.addEventListener('click',e=>{
      if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
      e.preventDefault();
      full.src=a.href;
      full.alt=a.querySelector('img').alt;
      dialog.querySelector('a').href=a.href;
      dialog.showModal();
    }));
    dialog.querySelector('button').addEventListener('click',()=>dialog.close());
    dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
    dialog.addEventListener('close',()=>full.removeAttribute('src'));
  }
  const copy=$('[data-copy]');
  if(copy) {
    const label=copy.querySelector('span'), initial=label.textContent;
    copy.addEventListener('click',async()=>{
      const code=$('.bib code');
      let done=false;
      try {await navigator.clipboard.writeText(code.textContent);done=true;} catch {
        const sel=window.getSelection();
        const range=document.createRange();
        range.selectNodeContents(code);
        sel.removeAllRanges();sel.addRange(range);
        try{done=document.execCommand('copy');}catch{}
        if(done)sel.removeAllRanges();
      }
      label.textContent=done?pick('已复制','Copied'):pick('引文已选中，请手动复制','Citation selected. Copy the selection.');
      setTimeout(()=>{label.textContent=initial;},2300);
    });
  }
})();
