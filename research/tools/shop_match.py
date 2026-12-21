"""Match whole shop product lists against the catalogue, to find cases sold for two or more models.
Usage: py -X utf8 research/tools/shop_match.py DIR   (DIR holds the saved sitemaps: hs1/hs2.xml homescreen.pl,
mt1/mt2.xml mytrendyphone.co.uk, sub*.xml vopmart.com and giztop.com,
gen_*.xml any other shop whose product addresses name the models). Writes DIR/new.json.
Output needs vetting by hand: glass, pouches and misread names (such as Buds 4 read as Buds) get through."""
import re,html,json,collections,sys
R=''; H=sys.argv[1]
D=json.load(open(R+'data.json',encoding='utf-8'))['groups']
names={}; info={}
grp=collections.defaultdict(set)
for g in D:
    al={x[0] for x in g.get('also',[])}
    for i,m in enumerate(g['models']):
        grp[m].add(g['id']); names[m]=g['device']; info[m]=(g.get('dims') or ['']*99)[i]
def tok(s):
    s=s.lower().replace('+',' plus ').replace('(',' ').replace(')',' ')
    return re.findall(r'(?<![0-9])[45]g(?![a-z0-9])|1st|2nd|3rd|[4-9]th|[a-z]+|[0-9]+',re.sub(r'(?<=[a-z0-9])(?=[45]g(?![a-z0-9]))',' ',s) if 0 else s)
PFX=['iphone','ipad','galaxy','redmi','poco','realme','oppo','vivo','honor','huawei','oneplus','motorola','moto','xiaomi','nokia','xperia','pixel','infinix','tecno','asus','lg','htc','zte','lenovo','nubia','meizu','tcl','alcatel','nothing','cmf','note','nova','mate','nord','reno','find','edge','watch','tab','airpods','buds','mi','apple','blade','hot','smart','spark','camon','neo','narzo','magic','razr','pura','iqoo','k','rog','phone','zenfone']
full=collections.defaultdict(list); short=collections.defaultdict(list)
NOISE={'Galaxy Light','Galaxy A','Galaxy S','Redmi','Redmi Note','Redmi Pro','Oppo Find','Honor Magic','Galaxy Mini','Galaxy Note','Galaxy Tab','Galaxy Ace','Honor Note','Galaxy Pro','Galaxy Star','Galaxy Fit','Oppo Mirror'}
for m in names:
    if m in NOISE: continue
    t=tuple(tok(m)); full[t].append(m)
    if t[0] in('galaxy','xperia','pixel','moto','redmi','poco','iphone','nokia'): pass
    if t[0]=='xiaomi' and len(t)>1 and t[1]!='mi': full[('mi',)+t[1:]].append(m)
    i=0
    while i<len(t)-1 and t[i] in PFX and len(t[:i+1])<4:
        i+=1; short[(t[:i],t[i:])].append(m)
L=max(map(len,full))
def find(text):
    T=tok(text); out=[]; i=0; seen=set(); last=None
    while i<len(T):
        hit=None
        for n in range(min(L,len(T)-i),0,-1):
            k=tuple(T[i:i+n])
            if k in full: hit=(n,full[k],k); break
        best=hit[0] if hit else 0
        if last:
            for p in range(len(last),0,-1):
                for n in range(min(L,len(T)-i),best,-1):
                    k=(last[:p],tuple(T[i:i+n]))
                    if k in short: hit=(n,short[k],last[:p]+k[1]); best=n; break
        if hit:
            n,ms,k=hit
            out+=ms; last=k; i+=n
            while i<len(T) and T[i] in('4g','5g','lte'):
                for kk in (k+(T[i],),):
                    if kk in full: out+=full[kk]
                i+=1
            continue
        i+=1
    return list(dict.fromkeys(out))
P=[]
for f in('hs1.xml','hs2.xml'):
    for u in re.findall(r'<loc>([^<]*)',open(f'{H}/{f}',encoding='utf-8').read()):
        s=u.rsplit('/',1)[1]; s=re.sub(r'^\d+-','',s); s=re.sub(r'(-\d{12,14})?\.html$','',s); P.append(('homescreen',u,s.replace('-',' ')))
for f in('mt1.xml','mt2.xml'):
    for u in re.findall(r'<loc>([^<]*)',open(f'{H}/{f}',encoding='utf-8').read()):
        s=u.rsplit('/',1)[1]
        if s.startswith('old-'): continue
        P.append(('mytrendyphone',u,re.sub(r'-\d+p\.html$','',s).replace('-',' ')))
import glob
for f in sorted(glob.glob(H+'/sub*.xml')):
    for b in re.findall(r'<url>(.*?)</url>',open(f,encoding='utf-8').read(),re.S):
        u=re.search(r'<loc>([^<]*)',b).group(1); t=re.search(r'<image:title>([^<]*)',b)
        s=html.unescape(html.unescape(t.group(1))) if t else u.rsplit('/',1)[1].replace('-',' ').replace('.html','')
        s=re.sub(r'<!\[CDATA\[|\]\]>','',s)
        P.append(('vopmart' if 'vopmart' in u else 'giztop',u,s))
for f in sorted(glob.glob(H+'/gen_*.xml')):
    # Any other shop sitemap: the product name is read from the last part of each address.
    for u in re.findall(r'<loc>([^<]*)',open(f,encoding='utf-8',errors='replace').read()):
        s=u.rstrip('/').rsplit('/',1)[1]; s=re.sub(r'\.html?$','',s); s=re.sub(r'-\d{4,}$','',s)
        P.append((u.split('/')[2].replace('www.',''),u,s.replace('-',' ')))
BAD=re.compile(r'glass|szk|folia|film|protector|protection lens|lens|charg|cable|strap|band\b|battery|flex|lcd|display|holder|stylus|pencil|sticker|hydro|paperscreen|foil|mount|adapter|speaker|sim |tray|housing|back cover battery|pouch|universal|skin sticker|diamond|keyboard cover|hofi|whitestone|screen|arm|belt',re.I)
GOOD=re.compile(r'armor|case|h[uü]e?lle|hoes|cover|etui|flip|wallet|folio|shield|tpu|silicon|bumper|book|skin|smooth|magsafe|frosted|hybrid|leather|wozinsky|spigen|ringke|nillkin|dux|tech protect|uag|otterbox|crong|bizon',re.I)
def main():
    S=collections.defaultdict(list)
    for sh,u,t in P:
        t2=re.sub(r'(?i)armor ring|armor','ARMR',t)
        if BAD.search(re.sub(r'(?i)camera lens protection|lens protection|with .*holder|card holder|diamond pattern','',t2)) or not GOOD.search(t): continue
        ms=find(t)
        if len(ms)<2: continue
        S[frozenset(ms)].append((sh,u,t))
    return S
if __name__=='__main__':
    S=main(); print(len(P),'products',len(S),'sets')
    n=0; rows=[]
    def dim(m):
        x=re.findall(r'[\d.]+',info[m] or ''); return [float(v) for v in x[:3]] if len(x)>=3 else None
    for ms,l in S.items():
        if set.intersection(*[grp[m] for m in ms]): continue
        d=[dim(m) for m in ms]
        ok=all(d) and max(x[0] for x in d)-min(x[0] for x in d)<=0.8 and max(x[1] for x in d)-min(x[1] for x in d)<=0.6 and max(x[2] for x in d)-min(x[2] for x in d)<=0.9
        if all(d) and not ok: continue
        rows.append((ms,l))
    json.dump([[sorted(a),b] for a,b in rows],open(H+'/new.json','w',encoding='utf-8'),ensure_ascii=False)
    print(len(rows),'not in one group')
    c=collections.Counter(names[next(iter(a))] for a,b in rows); print(c)
