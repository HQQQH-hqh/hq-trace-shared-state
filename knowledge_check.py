"""Read-only integrity check for the public HQ Trace field catalog. Python 3.10+."""
from pathlib import Path
from urllib.parse import urlsplit
import argparse,collections,hashlib,json,re
def require(condition,reason):
 if not condition:raise ValueError(reason)
def unique(pairs):
 obj={}
 for k,v in pairs:
  require(k not in obj,'JSON 对象含重复键')
  obj[k]=v
 return obj
def load(f):return json.loads(f.read_text('utf-8-sig'),object_pairs_hook=unique)
def words(t):return type(t)is str and t==t.strip() and bool(t) and not re.search(r'[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069]',t)
def changes(previous,new):
 def effective(doc):
  r=doc['sources']
  return {p['id']:(p,[r[q]for q in p['refs']])for p in doc['entries']}
 a=effective(previous);b=effective(new)
 return dict(added=sorted(b.keys()-a.keys()),removed=sorted(a.keys()-b.keys()),changed=sorted(k for k in b.keys()&a.keys()if a[k]!=b[k]),sameVersion=previous['version']==new['version'])
def check(book,deck):
 require(set(book)=={'version','domains','entries','sources'}and set(deck)=={'version','purpose','pairs'},'资料或对照表的顶层结构不一致')
 require(words(book["version"])and book['version']==deck['version'],'资料和练习版本不同')
 domains=book['domains'];refs=book['sources']
 require(domains and refs and all(words(v)for v in domains.values()),'缺少领域或来源')
 sources=set();urls=set()
 for r,ref in refs.items():
  require(words(r)and set(ref)=={'label','url'}and words(ref['label'])and words(ref['url']),'来源格式不完整')
  link=urlsplit(ref['url'])
  require(link.scheme=='https'and link.hostname and not link.username and not link.password and not re.search(r'[\s\\]',ref['url']),'来源链接格式异常')
  require(ref['url']not in urls,'同一链接可复用已有来源编号')
  urls.add(ref['url'])
 ids=set();counts=collections.Counter()
 for p in book['entries']:
  require(set(p)=={'id','domain','title','terms','definition','boundary','refs'}and all(words(p[k])for k in p if k!='refs'),'条目字段不完整')
  k=p['id'];domain=k.partition('.')[0]
  require(re.fullmatch(r'[a-z][a-z0-9_-]*\.[a-z][a-z0-9_.-]*',k)and k not in ids,'编号重复或格式异常')
  require(domains.get(domain)==p['domain'],'编号领域与显示名称不一致')
  require(p['definition']!=p['boundary'],'缺少独立判断边界')
  require(type(p['refs'])is list and p['refs']and len(set(p['refs']))==len(p['refs'])and set(p['refs'])<=refs.keys(),'缺少出处或存在无效引用')
  sources.update(p['refs']);ids.add(k);counts[domain]+=1
 require(ids and sources==refs.keys(),'存在未引用的来源')
 covered=set();seen=set()
 for pair in deck['pairs']:
  require(set(pair)=={'id','example','counterexample'}and pair['id']in ids-covered,'练习编号无对应字段或已重复')
  covered.add(pair['id'])
  for key in ['example','counterexample']:
   v=pair[key];require(words(v)and v not in seen,'练习为空或重复')
   seen.add(v)
 require(ids==covered,'存在没有正反例的条目')
 return dict(version=book['version'],entries=len(ids),sources=len(sources),statements=len(seen),byDomain=dict(counts))
def main():
 here=Path(__file__).resolve().parent
 default=['KNOWLEDGE.json','KNOWLEDGE_CHECKS.json'] if (here/'KNOWLEDGE.json').is_file()else ['取证字段库.json','字段辨析.json']
 arg=argparse.ArgumentParser(description='检查字段、来源和正反例的结构。内容正确性须回到原始文档另核。')
 arg.add_argument('catalog',type=Path,nargs='?',default=here/default[0])
 arg.add_argument('checks',type=Path,nargs='?',default=here/default[1])
 arg.add_argument('--previous',type=Path)
 args=arg.parse_args()
 book=load(args.catalog);summ=check(book,load(args.checks))
 summ['sha256']=hashlib.sha256(args.catalog.read_bytes()).hexdigest()
 if args.previous:summ['diff']=changes(load(args.previous),book)
 print(json.dumps(summ,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
