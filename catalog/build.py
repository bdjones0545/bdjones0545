from html import escape as e
import json, os
from pathlib import Path
from products import products, resources
from guides import guides

root = Path(__file__).resolve().parents[1]
docs = root/'docs'
base = os.environ.get('CATALOG_URL','https://bdjones0545.github.io/bdjones0545/').rstrip('/')+'/'
groups = list(dict.fromkeys(a['category'] for a in products))
assert len({a['id'] for a in products}) == len(products)

def write(name, value):
    (docs/name).write_text(value.strip()+'\n',encoding='utf-8')

def encode(value):
    return json.dumps(value, ensure_ascii=False, indent=2).replace('<',r'\u003c')

def schema(a):
    kind = 'SoftwareSourceCode' if a['category']==groups[3] else 'SoftwareApplication'
    if a['id']=='jaspicon': kind='Service'
    if a['id']=='jaspicon-starter': kind='CreativeWork'
    data = {'@type':kind,'name':a['name'],'url':a['url'],'description':a['task']+'. '+a['description']}
    if kind=='SoftwareApplication':
        data['applicationCategory']={groups[0]:'BusinessApplication',groups[1]:'SportsApplication',groups[2]:'GameApplication'}[a['category']]
        if a['id']=='bar-math':data['applicationCategory']='EducationalApplication'
        if a['id']=='trainefficiency':data['applicationCategory']='BusinessApplication'
        stores = [v for k,v in a['links'].items() if k in ('App Store','Google Play')]
        if stores: data['downloadUrl']=stores
    if a.get('resource'):
        data['subjectOf']={'@type':'WebPage','url':a['resource']['url'],'name':a['resource']['title']}
    return data

def mark(a):
    slug=a['id']
    for path in (docs/'icons').glob(slug+'.*'):
        return f'<img class="icon {slug}" alt="" width="48" height="48" src="icons/{path.name}">'
    label={'xelerate':'X','bunkum':'B!','workforcio-gateway':'>_','agentexchange-sdk':'{}','elixir-check':'✓','webmcp-kit':'&lt;/&gt;','jaspicon-starter':'CSV'}[slug]
    return f'<span class="icon {slug}" aria-hidden="true">{label}</span>'

arrow='<svg width="15" height="15" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 13 13 3M4 3h9v9" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
def tile(a):
    links=''.join(f'<a href="{e(v)}" aria-label="{e(a["name"]+" · "+k)}">{e(k)}</a>' for k,v in a['links'].items() if v!=a['url'] or k=='App Store')
    if not links:
        link='View on GitHub' if a['category']==groups[3] else 'App Store' if a['id']=='xelerate' else 'Open app'
        links=f'<a href="{a["url"]}" aria-label="{link} · {e(a["name"])}">{link}</a>'
    return f'''<article id="{a['id']}">
      <h2><a href="{a['url']}">{mark(a)}<span>{e(a['name'])}</span>{arrow}</a></h2>
      <h3>{e(a['task'])}</h3><p>{e(a['description'])}</p>
      <div class="links">{links}</div>
    </article>'''

def build():
    for a in products:
        if a['id'] not in resources: continue
        [(title, url)] = [(label, link) for label, link in resources[a['id']].items() if link.endswith('.html')]
        a['resource'] = {'title':title,'url':url,'text':url.removesuffix('.html')+'.txt','requiresAccount':False}
        if a['id']!='xelerate':
            a['resource']['productRecord']=a['url']+'product.json'
            a['resource']['guide']=a['url']+'llms.txt'
    listing={'version':1,'products':products}
    write('catalog.json',encode(listing))
    general=['# Apps and tools by Bryan Jones','', '> Find a product by task. The catalog contains public information only. Each app controls access to its own features.','',f'- [JSON catalog]({base}catalog.json)']
    md=['# Apps and tools by Bryan Jones','','[Download the product catalog](catalog.json) · [Read the agent guide](llms.txt)']
    sections=[]
    for i,g in enumerate(groups):
        general+=['','## '+g,'']
        md+=['','## '+g,'','| Task | Product | Links |','| --- | --- | --- |']
        cards=[]
        slug,short,title,lead,choices=guides[i]
        filename=slug+'.html'
        general.append(f'- [{title}]({base}{filename})')
        md.insert(-2,f'[{title}]({slug}.md)\n')
        guide_md=['# '+title,'',lead,'']
        entries=[]
        for heading,ident,link,body in choices:
            item=next(r for r in products if r['id']==ident)
            href=item['links'][link] if link else item['url']
            label=link or ('View on GitHub' if item['category']==groups[3] else 'Open app')
            guide_md.extend(['## '+heading,'',body,'',f'[{item["name"]} · {label}]({href})',''])
            entries.append(f'<section><div>{mark(item)}</div><div><h2>{e(heading)}</h2><p>{e(body)}</p><a href="{e(href)}">{e(item["name"])} · {e(label)} {arrow}</a></div></section>')
        write(slug+'.md','\n'.join(guide_md+['[Browse all apps](INDEX.md)']))
        write(filename,f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Bryan Jones</title><meta name="description" content="{e(lead)}">
<link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css"><link rel="canonical" href="{base}{filename}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(lead)}"><meta property="og:image" content="{base}share.png">
<meta property="og:type" content="article"><meta property="og:url" content="{base}{filename}"></head>
<body class="guide"><header class="mast"><a href="index.html"><img src="mark.svg" width="32" height="32" alt=""> Bryan Jones</a><a href="index.html">All apps</a></header>
<main><h1>{e(title)}</h1><p>{e(lead)}</p>{''.join(entries)}</main>
<footer><a href="index.html">← Browse all apps</a><a href="catalog.json">JSON catalog</a></footer></body></html>''')
        for a in products:
            if a['category']!=g:continue
            cards.append(tile(a))
            label=f"[{a['name']}]({a['url']})"
            links=' · '.join(f'[{k}]({v})' for k,v in a['links'].items() if v!=a['url'] or k=='App Store')
            if not links:links='GitHub' if g==groups[3] else 'App Store' if a['id']=='xelerate' else 'Web'
            md.append(f"| {a['task']} | {label} | {links} |")
            general.append(f"- {label} · {a['task']}. {a['description']}"+(' '+links if links else ''))
            if 'resource' in a:
                resource=a['resource']
                general.append('  [Plain text]('+resource['text']+')'+(' · [Product record]('+resource['productRecord']+')' if 'productRecord' in resource else ''))
            if 'agentAccess' in a:general.append('  '+a['agentAccess']['requires'])
        sections.append(f'<section aria-label="{e(g)}"><header><span>0{i+1}</span><h2>{e(g)}</h2><a class="read" href="{filename}">Read guide →</a></header><div class="grid">{"".join(cards)}</div></section>')
    write('llms.txt','\n'.join(general))
    write('INDEX.md','\n'.join(md))
    locations="".join(f'<url><loc>{e(base+name)}</loc></url>' for name in ['','strength-program-template.html']+[g[0]+'.html' for g in guides])
    write('sitemap.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locations}</urlset>')
    (docs/'.nojekyll').touch()
    graph={'@context':'https://schema.org','@type':'CollectionPage','name':'Apps and tools by Bryan Jones','url':base,
           'mainEntity':{'@type':'ItemList','numberOfItems':len(products),'itemListElement':[{'@type':'ListItem','position':i,'item':schema(a)} for i,a in enumerate(products,1)]}}
    filters=''.join(f'<button aria-pressed="{str(g=="All").lower()}">{e(g)}</button>' for g in ['All']+groups)
    write('index.html',f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Apps and tools by Bryan Jones | AI, training, sports and games</title>
<meta name="description" content="Find an app by task. Compare AI agents, build a workout, review lacrosse tests or pick a party game. Open demos, store listings and developer guides.">
<link rel="canonical" href="{base}">
<link rel="alternate" href="catalog.json" type="application/json" title="Product catalog">
<link rel="alternate" href="llms.txt" type="text/plain" title="Agent guide">
<link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css">
<meta property="og:type" content="website"><meta property="og:url" content="{base}">
<meta property="og:title" content="Apps and tools by Bryan Jones"><meta property="og:description" content="Find an app by task, try a demo or go straight to the store.">
<meta property="og:image" content="{base}share.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{encode(graph)}</script>
<script type="application/json" id="catalog">{encode(listing)}</script><script defer src="search.js"></script>
</head><body>
<a class="skip" href="#list">Skip to products</a>
<header class="mast"><a href="index.html"><img src="mark.svg" width="32" height="32" alt="">Bryan Jones</a>
<nav aria-label="Resources"><a href="llms.txt">Agent guide</a><a href="catalog.json">JSON {arrow}</a></nav></header>
<main><div class="hero"><div><div class="kicker">App directory</div><h1>What do you<br>want to <em>do?</em></h1></div>
<div class="tools" hidden><label><svg aria-hidden="true" viewBox="0 0 24 24" width="23" height="23"><g stroke="currentColor" fill="none" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></g></svg><input type="search" aria-label="Search apps and tasks" placeholder="Search apps and tasks" autocomplete="off"><kbd>/</kbd></label>
<div class="suggest">Try <button>hire an agent</button><button>plan workouts</button><button>party game</button></div></div></div>
<div class="bar" hidden><div aria-label="Category" role="group">{filters}</div>
<select aria-label="Platform"><option>All platforms</option><option>App Store</option><option>Google Play</option><option>GitHub</option></select></div>
<div class="result" hidden><span role="status"></span><button>Clear filters</button></div>
<div id="list" tabindex="-1">{''.join(sections)}</div></main>
<footer><a href="https://github.com/bdjones0545">Bryan Jones on GitHub {arrow}</a><a href="https://www.efficiencystrengthtraining.com/programs">In-person training in Bluffton {arrow}</a></footer>
</body></html>''')

if __name__=='__main__':build()
