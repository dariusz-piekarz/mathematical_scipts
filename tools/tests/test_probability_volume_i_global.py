import json,re,collections,subprocess
from pathlib import Path
from application.backend.latex_parser import parse_document,module_id
from application.backend.label_registry import Owner,resolve
books=json.load(open('catalog/books.json'))['books']; book=next(b for b in books if b['id']=='probability_volume_i')
paths={module_id(Path(p)):p for b in books for p in b['chapters']+b.get('supplements',[])}
docs=[parse_document(Path(p).read_text(),p) for p in book['chapters']]
targets={r.target.split('::')[0] for d in docs for r in d.references if '::' in r.target}
external=sorted(targets-{d.id for d in docs}|{module_id(Path(p)) for b in books if b['id'] in ['probability_volume_ii','probability_volume_iii','probability_volume_iv'] for p in b['chapters']})
others=[parse_document(Path(paths[x]).read_text(),paths[x]) for x in external]
owners=[Owner(d.id,l.name) for d in docs+others for l in d.labels]
counter=collections.Counter(); forward=[]; refs=[]; units={}; proofs=0; examples=0; unresolved=[]; used=set()
for d,p in zip(docs,book['chapters']):
 s=Path(p).read_text(); u=[]
 for m in re.finditer(r'\\begin\{(twierdzenie|lemat|stwierdzenie|fakt|wniosek|definicja|przyklad|kontrprzyklad|uwaga)\}(?:\[([^\]]*)\])?',s):
  end=s.find('\\end{'+m[1]+'}',m.end());assert end>=0
  match=re.search(r'\\label\{([^}]+)\}',s[m.end():end]);start=s.count('\n',0,m.start())+1; finish=s.count('\n',0,end)+1
  u.append({'kind':m[1],'title':m[2] or '', 'label':match[1] if match else None,'lines':[start,finish]})
 cnt=len(re.findall(r'\\begin\{proof\}',s)); ex=len(re.findall(r'\\begin\{(?:przyklad|kontrprzyklad)\}',s)); proofs+=cnt; examples+=ex
 blob=subprocess.check_output(['git','hash-object',p]).decode().strip()
 i=Path(p).name[:2]; reports=sorted(str(q) for q in Path('audits/probability_volume_i').glob(f'2026-12-29-RP1-{i}-*.md'))
 if i=='02': reports=['audits/probability_volume_i/2026-12-29-RP1-01-02-audyt.md']
 assert reports,(d.id,p)
 units[d.id]={'path':p,'blob':blob,'proofs':cnt,'examples':ex,'units':u,'reports':reports}
 for r in d.references:
  t=resolve(d.id,r.target,owners)
  if not t.owner:
   m=re.match(r'^(II|III|IV)-(.*)$',r.target)
   if m:
    prefix={'II':'P2-','III':'P3-','IV':'P4-'}[m[1]]
    candidates=[o for o in owners if o.document_id.startswith(prefix) and o.label==m[2]]
    if len(candidates)==1: 
     o=candidates[0];counter['xr']+=1;refs.append({'source':d.id,'target':r.target,'owner':o.occurrence_id});used.add(o.document_id);continue
   unresolved.append((d.id,r.target,str(t)));continue
  k='intra' if t.owner.document_id.startswith('P1-') else 'external'
  counter[k]+=1
  if k=='external': used.add(t.owner.document_id)
  if k=='intra' and t.owner.document_id>d.id: forward.append((d.id,r.target,t.owner.document_id))
  refs.append({'source':d.id,'target':r.target,'owner':t.owner.occurrence_id})
 print(d.id,len(u),cnt,ex,len(d.references),len(d.labels),blob)
data={'source_base':subprocess.check_output(['git','rev-parse','HEAD']).decode().strip(),'chapters':units,'references':refs,'dependencies':{x:{'path':paths[x],'blob':subprocess.check_output(['git','hash-object',paths[x]]).decode().strip()} for x in sorted(used)}}
assert len(docs)==22 and len(set(d.id for d in docs))==22
assert [d.id for d in docs]==[f'P1-{i:02d}' for i in range(22)]
assert re.findall(r'\\input\{../../([^}]+)\}',Path(book['entrypoint']).read_text())==book['chapters']
assert all((Path('drafts/pl/probability_volume_i')/Path(p).name).read_bytes()==Path(p).read_bytes() for p in book['chapters'][16:])
labels=collections.Counter(x for p in book['chapters'] for x in re.findall(r'\\label\{([^}]+)\}',Path(p).read_text()))
assert all(n==1 for n in labels.values())
xrlabels=collections.Counter()
for roman, suffix in [('II','ii'),('III','iii'),('IV','iv')]:
 for p in Path('chapters/pl/probability_volume_'+suffix).glob('*.tex'):
  xrlabels.update(roman+'-'+x for x in re.findall(r'\\label\{([^}]+)\}',p.read_text()))
rawrefs=[x for p in book['chapters'] for x in re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',Path(p).read_text())]
assert all(labels[x]==1 or xrlabels[x]==1 for x in rawrefs)
print('RAW REFS',len(rawrefs),'XR',sum(x in xrlabels for x in rawrefs))
print('TOTAL',sum(len(x['units']) for x in units.values()),proofs,examples,sum(len(d.labels) for d in docs),counter,'external owners',len(used))
print('FORWARD',forward)
print('UNRESOLVED',unresolved)
assert not unresolved
