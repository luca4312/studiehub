"""Gebruik: python3 -I /tmp/themes/contrast.py /tmp/srv/themes/NAAM.kleur.css
Checkt WCAG-contrast van de thema-tokens in licht en donker. Ontbrekende tokens vallen terug op de basis (:root in index.html)."""
import re,sys
base=open('/mnt/project-files/studietool/index.html',encoding='utf-8').read()
bm=re.search(r':root\{color-scheme:light dark;([^}]*)\}',base).group(1)
def parse(txt):
    d={}
    for m in re.finditer(r'--([\w-]+)\s*:\s*(light-dark\(\s*([^,()]+?)\s*,\s*([^()]+?)\s*\)|[^;}]+)',txt):
        if m.group(3): d[m.group(1)]=(m.group(3).strip(),m.group(4).strip())
        else: v=m.group(2).strip(); d[m.group(1)]=(v,v)
    return d
tok=parse(bm); tok.update(parse(open(sys.argv[1]).read()))
def rgb(h):
    h=h.strip().lstrip('#')
    if len(h)==3:h=''.join(c*2 for c in h)
    if not re.fullmatch(r'[0-9a-fA-F]{6}',h): return None
    return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def L(c):
    c=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    a,b=rgb(a),rgb(b)
    if a is None or b is None: return None
    x,y=sorted([L(a),L(b)],reverse=True); return (x+.05)/(y+.05)
pairs=[('ink','land',4.5),('ink','card',4.5),('ink','sea',4.5),('soft','land',4.5),('soft','card',4.5),('soft','sea',4.5),
('brown','card',4.5),('brown','land',4.5),('brown','sea',4.5),('mag','card',4.5),('mag','land',4.5),('ok','card',4.5),('bad','card',4.5),
('land','ink',4.5),('on-mag','mag',4.5),('on-ok','ok',4.5),('on-bad','bad',4.5),('on-brown','brown',4.5),
('ink','good-bg',4.5),('ink','bad-bg',4.5),('ink','note-bg',4.5),('code-ink','code-bg',7),
('hk','code-bg',4.5),('hs','code-bg',4.5),('hc','code-bg',4.5),('hn','code-bg',4.5),('hb','code-bg',4.5),('line','card',1.25)]
fail=0
for mode,i in (('licht',0),('donker',1)):
    for a,b,need in pairs:
        if a not in tok or b not in tok: print(mode,a,b,'ONTBREEKT');fail+=1;continue
        r=cr(tok[a][i],tok[b][i])
        if r is None: print(mode,a,'op',b,'geen #hex, niet te checken:',tok[a][i],tok[b][i]);continue
        ok=r>=need; fail+=not ok
        print(('OK  ' if ok else 'FOUT'),mode,f'{a} op {b}: {r:.2f} (nodig {need})')
print('KLAAR, fouten:',fail)
