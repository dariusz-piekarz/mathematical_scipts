"""Check the approved schematic's geometry and mobile layout structure, not raster rendering."""
from pathlib import Path
import math,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[2]
s=(root/'application/frontend/plots/ani3_spherical_completeness.html').read_text(encoding='utf-8')
panels=re.findall(r'<svg.*?</svg>',s,re.S);assert len(panels)==2
ns={'s':'http://www.w3.org/2000/svg'}
for panel in panels:
    r=ET.fromstring(panel);assert r.attrib['role']=='img'
    circles=r.findall('s:g/s:circle',ns);assert len(circles)==4
    for a,b in zip(circles,circles[1:]):
        dx=float(a.attrib['cx'])-float(b.attrib['cx']);dy=float(a.attrib['cy'])-float(b.attrib['cy'])
        assert math.hypot(dx,dy)+float(b.attrib['r'])<=float(a.attrib['r'])
assert '⋂ Bₙ ≠ ∅' in s and '⋂ Bₙ = ∅' in s and 'nie model euklidesowy' in s
assert 'grid-template-columns:1fr' in s
print('2 panels; 6 nesting relations, labels and responsive layout PRESENT (not browser render)')
