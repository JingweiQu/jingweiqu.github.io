"""Local link and bilingual content checks for the generated pages."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
import json
site=Path(__file__).resolve().parent
root=site.parent
class Page(HTMLParser):
    def __init__(self,p):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.alt=None
        self.active=0
        self.feed(p.read_text(encoding='utf-8'))
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,a['id']
            self.ids.add(a['id'])
        if tag=='img':assert 'alt' in a
        if tag=='a' and a.get('class')=='language':self.alt=a['href']
        if a.get('aria-current')=='page':self.active+=1
        if tag in ['link','script','a','img']:
            for k in ('href','src'):
                if k in a:self.links.append(a[k])
paths=[root/prefix/(slug+'.html') for prefix in ('','ch') for slug in ['index','publication','project','funding','teaching','award','student']]
keys=json.loads((site/'src/papers.json').read_text(encoding='utf-8'))
paths.extend(root/prefix/'project'/k/'index.html' for prefix in ('','ch') for k in keys)
pages={p:Page(p) for p in paths}
for prefix in ('','ch'):
    home=root/prefix/'index.html'
    assert {'join','service','review','membership'}<=pages[home].ids
    assert 'index.html#join' in pages[root/prefix/'student.html'].links
    assert '#service' in pages[home].links
    bio=home.read_text(encoding='utf-8').split('<section id="biography">')[1].split('</section>')[0]
    assert bio.count('<p>')==1,home
refs=0
for p,t in pages.items():
    assert t.active==1 and t.alt,p
    assert not any(urlsplit(h).path.endswith('service.html') for h in t.links),p
    partner=(p.parent/t.alt).resolve()
    assert pages[partner].ids==t.ids,p
    assert (partner.parent/pages[partner].alt).resolve()==p,p
    for link in t.links:
        ref=urlsplit(link)
        if ref.scheme:continue
        target=(p.parent/unquote(ref.path)).resolve() if ref.path else p
        assert target.is_file() and root in target.parents,(p,link)
        if ref.fragment:assert ref.fragment in pages[target].ids,(p,link)
        refs+=1
for key,pre in [('publications','paper-'),('patents','patent-')]:
    entries=json.loads((site/'src'/(key+'.json')).read_text(encoding='utf-8'))
    for lang in ('ch',''):
        ids=pages[root/lang/'publication.html'].ids
        assert len([s for s in ids if s.startswith(pre)])==len(entries)
pubs=json.loads((site/'src/publications.json').read_text(encoding='utf-8'))
for rec in pubs:
    assert rec.get('ccf') in (None,'A','B','C') and rec.get('th') in (None,'A','B','C'),rec['id']
    assert not ('PDF' in rec['links'] and 'Paper' in rec['links']), rec['id']
    for lang in ('ch',''):
        assert 'paper-'+rec['id'] in pages[root/lang/'publication.html'].ids
    assert rec.get('conditional') or {'PDF','Paper'}.intersection(rec['links']), rec['id']
assert (root/'assets/network.svg').is_file()
print(f'{len(pages)} HTML pages, {refs} local references. Page pairs, IDs, anchors and local resources verified.')

