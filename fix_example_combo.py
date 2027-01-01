# 🔴 もう実行しないこと。
# これは mjs 版の後処理で、docs/examples/week11-example.xlsx を直接書き換える。
# openpyxl 版（make_example_workbooks.py）は複合グラフをそのまま作れるので不要。
# 公開済みのブックは既にこの処理を通っているため、もう一度かけると壊れる。
# もとの作りを残すために置いてある。
"""The spreadsheet exporter cannot serialize combo charts; preserve its range-backed series
and use the standard OOXML two-axis line/column group structure."""
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
from copy import deepcopy
from pathlib import Path
from tempfile import NamedTemporaryFile
p=Path('docs/examples/week11-example.xlsx')
C='http://schemas.openxmlformats.org/drawingml/2006/chart'; A='http://schemas.openxmlformats.org/drawingml/2006/main'; q=lambda k:'{'+C+'}'+k
def new(k,v=None):
 t=E.Element(q(k))
 if v is not None:t.set('val',str(v))
 return t
def setv(t,k,v): t.find(q(k)).set('val',str(v))
with ZipFile(p) as z:
 files={n:z.read(n) for n in z.namelist()}
name='xl/drawings/charts/chart3.xml'
r=E.fromstring(files[name]);plot=r.find('.//'+q('plotArea'));bar=plot.find(q('barChart'))
series=bar.findall(q('ser')); assert len(series)==2
first=deepcopy(series[0]);bar.remove(series[0])
for tag in ['invertIfNegative','pictureOptions','shape']:
 for node in first.findall(q(tag)):first.remove(node)
sp=first.find(q('spPr'))
if sp is not None:
 for x in list(sp):sp.remove(x)
 ln=E.SubElement(sp,'{'+A+'}ln',w='25400');solid=E.SubElement(ln,'{'+A+'}solidFill');E.SubElement(solid,'{'+A+'}srgbClr',val='233B50')
line=new('lineChart');line.append(new('grouping','standard'));line.append(new('varyColors',0));line.append(first)
ids=[x.get('val') for x in bar.findall(q('axId'))];line.append(new('axId',ids[0]));line.append(new('axId',ids[1]))
# bar group secondary: add distinct category and value axes, with right value axis.
sid=['48650113','48672769']
for el,v in zip(bar.findall(q('axId')),sid):el.set('val',v)
cat=plot.find(q('catAx'));val=plot.find(q('valAx'));cat2=deepcopy(cat);val2=deepcopy(val)
setv(cat2,'axId',sid[0]);setv(cat2,'crossAx',sid[1]);setv(cat2,'delete',1)
setv(val2,'axId',sid[1]);setv(val2,'crossAx',sid[0]);setv(val2,'axPos','r')
for ax in [cat,cat2,val2]:
 for g in ax.findall(q('majorGridlines')):ax.remove(g)
for ax,mx in [(val,100),(val2,25)]:
 sc=ax.find(q('scaling'));setv(sc,'max',mx);setv(sc,'min',0)
 # cross-axis right position in Excel: crosses=max on secondary category axis or value axis cross relation.
 if ax is val2:
  ci=ax.find(q('crossAx'));ax.insert(list(ax).index(ci)+1,new('crosses','max'))
plot.insert(list(plot).index(bar),line);plot.append(cat2);plot.append(val2)
files[name]=E.tostring(r,encoding='UTF-8',xml_declaration=True)
tmp=p.with_suffix('.tmp')
with ZipFile(tmp,'w',ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
tmp.replace(p)
print('Native combo patched: line + bar on two axes.')
