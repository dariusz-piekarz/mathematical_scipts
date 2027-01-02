"""Recreate the static ANI1-07 diagram from exact digits and valuations."""
from pathlib import Path
from html import escape
parts=[]
def add(x):parts.append(x)
def txt(x,y,s,size=14,color='#172033',weight='normal',anchor='start'):
    add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(s)}</text>')
def cell(cx,y,d,highlight=False):
    add(f'<rect x="{cx-16}" y="{y-17}" width="32" height="27" rx="4" fill="{"#fef3c7" if highlight else "#e2e8f0"}" stroke="{"#c2410c" if highlight else "#94a3b8"}" stroke-width="{2 if highlight else 1}"/>')
    txt(cx,y+2,str(d),15,'#172033','bold','middle')
def digit_value(ds,p):
    return sum(a*p**i for i,a in enumerate(ds))
def valuation(a,p):
    assert a
    k=0
    while a%p==0:
        k+=1
        a//=p
    return k
x,y=[1,2,0,1],[1,2,1,1]
X,Y=[1,0,2,0,0,0,1],[1,0,2,0,1,0,1]
assert (digit_value(x,3),digit_value(y,3))==(34,43)
assert valuation(digit_value(x,3)-digit_value(y,3),3)==2
assert valuation(digit_value(X,3)-digit_value(Y,3),3)==4
add('<svg xmlns="http://www.w3.org/2000/svg" width="760" height="525" viewBox="0 0 760 525" role="img" aria-labelledby="title desc"><title id="title">Dwa kontrprzykłady dotyczące pochodnej p-adycznej</title><desc id="desc">Wstawianie zer pomiędzy cyfry podwaja wartościowanie różnicy; dla funkcji G iloraz względem zera maleje, lecz iloraz dwóch zmiennych punktów rośnie.</desc><rect width="760" height="525" fill="white"/>')
txt(24,28,'A. Wstawianie zer między cyfry (p = 3)',18,weight='bold')
for i in range(7):txt(145+64*i,52,f'{i}',12,'#475569',anchor='middle')
txt(24,76,'x = 34');txt(24,110,'y = 43');txt(24,155,'F(x)');txt(24,189,'F(y)')
for row,y in [([1,2,0,1],76),([1,2,1,1],110),([1,0,2,0,0,0,1],155),([1,0,2,0,1,0,1],189)]:
    for i,d in enumerate(row):cell(145+64*i,y,d,i==(2 if len(row)==4 else 4))
txt(24,218,'Pierwsza różna cyfra: pozycja 2 → pozycja 4. Cyfry zapisano od najmniej znaczącej.',14)
txt(24,239,'|x−y|₃ = 3⁻²,   |F(x)−F(y)|₃ = 3⁻⁴ = |x−y|₃².',15,'#0f766e','bold')
add('<line x1="24" x2="736" y1="252" y2="252" stroke="#cbd5e1"/>')
txt(24,279,'B. Funkcja G: pochodna zwykła zerowa, lecz brak pochodnej ścisłej w 0',16,weight='bold')
# log_p magnitudes from n=2..6, y centered at 401 
left,right=100,700; center=399; scale=12
for k in [-6,-4,-2,0,2,4,6]:
    yy=center-k*scale
    add(f'<line x1="{left}" y1="{yy}" x2="{right}" y2="{yy}" stroke="#e2e8f0"/>')
    txt(left-10,yy+4,str(k),12,'#475569',anchor='end')
for n in range(2,7):
    xx=left+(n-2)*(right-left)/4
    txt(xx,center+90,str(n),12,'#475569',anchor='middle')
for vals,color in [([1-n for n in range(2,7)],'#0d9488'),([n for n in range(2,7)],'#c2410c')]:
    pts=[(left+i*(right-left)/4,center-v*scale) for i,v in enumerate(vals)]
    add('<polyline fill="none" stroke="'+color+'" stroke-width="2.5" points="'+' '.join(f'{x},{y}' for x,y in pts)+'"/>')
    for x,y in pts:add(f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>')
txt(24,303,'logₚ normy ilorazu różnicowego',12,'#475569')
txt(400,326,'dwa zmienne punkty: n',13,'#c2410c','bold')
txt(125,463,'względem zera: 1−n',13,'#0d9488','bold')
txt(24,508,'n oznacza indeks kul Bₙ; położenia na osi nie są współrzędnymi punktów w ℚₚ.',13)
add('</svg>')
svg=''.join(parts)
p=Path(__file__).resolve().parents[1]/'ani1_derivative_counterexamples.html'
p.write_text('<!doctype html><html lang="pl"><meta charset="utf-8"><title>Kontrprzykłady do własności pochodnych rzeczywistych</title><style>body{margin:12px;background:white;font:15px system-ui}svg{width:100%;height:auto}</style><body>'+svg+'<p><b>A.</b> Wstawienie zera po każdej cyfrze zachowuje iniektywność, ale podwaja wartościowanie różnicy: |F(x)−F(y)|ₚ=|x−y|ₚ², więc pochodna ścisła jest zerowa.</p><p><b>B.</b> Na kuli Bₙ funkcji G norma ilorazu względem zera wynosi p¹⁻ⁿ, lecz dla pary xₙ=pⁿ i yₙ=pⁿ+p³ⁿ⁻¹ norma ilorazu wynosi pⁿ. Pierwsza dąży do zera, druga do nieskończoności.</p></body></html>\n')
