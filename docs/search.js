(() => {
  const $ = s => document.querySelector(s);
  const rows = JSON.parse($('#catalog').textContent).products;
  const input = $('input'), platform = $('select[aria-label=Platform]'), buttons = [...document.querySelectorAll('.bar button')];
  const ignored = new Set('a an and or my our me the i want for on how can do to with from app apps find need is in by of your'.split(' '));
  const aliases = {iphone:'ios',ipad:'ios',android:'android',scheduling:'schedule',coaching:'coach',bookings:'booking',running:'run',ad:'ads',advertising:'ads',workouts:'workout',making:'make',agents:'agent',games:'game',drawing:'draw',recruiting:'recruit',training:'train',planning:'plan',built:'build',creating:'create',coding:'code'};
  function words(text) {
    return text.toLowerCase().split(/[^a-z0-9]+/).filter(s=>s && !ignored.has(s)).map(s=>aliases[s] || s);
  }
  function matches(a, q) {
    const text = [a.name,a.task,a.description,...a.keywords,...Object.keys(a.links),
      a.links['App Store']?'ios':'', a.links['Google Play']?'android':''].join(' ');
    const index = words(text);
    const compact = a.name.toLowerCase().replace(/[^a-z0-9]/g,'');
    return words(q).every(w=>compact.includes(w)||index.some(term=>term.startsWith(w)));
  }
  let category = 'All';
  const mobile=document.createElement('select');
  mobile.id='mobile-group';
  mobile.setAttribute('aria-label','Category');
  for(const b of buttons) mobile.add(new Option(b.textContent==='All'?'All categories':b.textContent,b.textContent));
  $('.bar').prepend(mobile);
  mobile.onchange=()=>{category=mobile.value;render()};
  const params=new URLSearchParams(location.search);
  input.value=params.get('q')||'';
  if(buttons.some(b=>b.textContent===params.get('category'))) category=params.get('category');
  if([...platform.options].some(o=>o.value===params.get('platform'))) platform.value=params.get('platform');
  function render() {
    const q=input.value.trim(), store=platform.value;
    mobile.value=category;
    buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.textContent===category)));
    let count=0;
    for(const a of rows) {
      const visible=(category==='All'||a.category===category) && (store==='All platforms'||a.links[store]|| (store==='GitHub' && a.url.startsWith('https://github.com/'))) && matches(a,q);
      document.getElementById(a.id).hidden=!visible;
      if(visible) count++;
    }
    for(const section of document.querySelectorAll('section')) section.hidden=!section.querySelector('article:not([hidden])');
    $('.result').hidden=!q && category==='All' && store==='All platforms';
    $('[role=status]').textContent=count?count+' result'+(count===1?'':'s'):'No matches. Try fewer words or clear the filters.';
    if(location.protocol.startsWith('http')) {
      const url=new URL(location.href);
      for(const [key,value] of Object.entries({q,platform:store==='All platforms'?'':store,category:category==='All'?'':category})) {
        if(value) url.searchParams.set(key,value); else url.searchParams.delete(key);
      }
      history.replaceState(null,'',url);
    }
  }
  function reset(){
    category='All';platform.selectedIndex=0;input.value='';
  }
  $('.result button').onclick=()=>{reset();render();input.focus()};
  for(const b of buttons) b.onclick=()=>{category=b.textContent;render()};
  for(const b of document.querySelectorAll('.suggest button')) b.onclick=()=>{reset();input.value=b.textContent;render();input.focus()};
  input.oninput=platform.onchange=render;
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&e.target!==input&&e.target.tagName!=='SELECT'){e.preventDefault();input.focus();input.select()}
  });
  $('.tools').hidden=$('.bar').hidden=false;
  render();
  // No sign-in, network requests, or page state are needed to search the public records.
  if(typeof navigator.modelContext?.registerTool==='function'){
    navigator.modelContext.registerTool({
      name:'search_bryan_jones_apps',
      description:'Find public apps and tools by task, product name or platform. Returns links and documented access requirements. Does not open or operate the apps.',
      inputSchema:{type:'object',properties:{query:{type:'string',description:'Short search terms such as lacrosse or party game. Empty returns all.'}},required:['query'],additionalProperties:false},
      annotations:{readOnlyHint:true},
      execute:async ({query})=>({content:[{type:'text',text:JSON.stringify(rows.filter(a=>matches(a,String(query))))}]})
    });
  }
})();
