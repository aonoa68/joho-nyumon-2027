"""Generate separate real-data examples. Raw data pinned in example_inputs for rebuild."""
from pathlib import Path
import csv,json,statistics,time,shutil,tempfile
from docx import Document
from docx.shared import Mm,Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
D=Path('docs/examples');D.mkdir(exist_ok=True,parents=True)
P=Path('example_inputs')
NDL='https://www.ndl.go.jp/library/news/261208_01'
UN='https://www.un.org/about-us/universal-declaration-of-human-rights'
MOFA='https://www.mofa.go.jp/Mofaj/Gaiko/udhr/1b_001.html'
EARTH='https://science.nasa.gov/resource/apollo-8s-iconic-earthrise/'
NPP='https://science.nasa.gov/resource/earth-by-suomi-npp/'
NASA='https://www.nasa.gov/nasa-brand-center/images-and-media/'
OECD='https://www.oecd.org/en/data/indicators/average-annual-wages.html'
R='https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/'
RD='https://vincentarelbundock.github.io/Rdatasets/'
AO='https://www.aozora.gr.jp/cards/000148/files/752_14964.html'
JOBS=[
 ['北見工業大学','事務補佐員（2026年12月採用予定）','Word・Excel等とメール等のPC操作を応募資格に記載','必須','記載なし','Excel等が明示。生成AIの明示なし。','https://www.kitami-it.ac.jp/universityoverview/saiyou/'],
 ['九州大学病院','研究支援課事務補佐員（2026年12月以降）','応募資格にExcel、Word、メール等の基本操作と資料作成','必須','記載なし','応募資格としてExcelが明示。生成AIの明示なし。','https://www.hosp.kyushu-u.ac.jp/recruit/detail/890/'],
 ['東北大学金属材料研究所','学際ハブ推進室事務補佐員（2026年12月募集）','応募条件にGoogle Workspace、Word、Excel、メール操作','必須','記載なし','Excelが応募条件。生成AIの明示なし。','https://www.imr.tohoku.ac.jp/ja/news/open_position/detail---id-856.html']]
S={}; W={}
def E(i,title,sections,tables,sources,files):
 S[str(i)]={'title':title,'sections':sections,'tables':tables,'sources':sources,'files':files}
def csvwrite(name,rows):
 with (D/name).open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f,lineterminator='\n').writerows(rows)
def read(n):return list(csv.DictReader((P/(n+'.csv')).open(encoding='utf-8-sig')))
def num(v):
 try:return float(v) if '.' in v else int(v)
 except:return v if v else 'NA'
def book(i,sheets,**opts):W[str(i)]={'sheets':sheets,**opts}
def sh(n,rows,formulas=None,**opts):return dict(name=n,rows=rows,formulas=formulas or {},**opts)
def files(i,*extras):return [('完成見本',f'week{i:02}-example.'+('docx' if i in [2,4,5,6,7,14] else 'xlsx')),*extras]
def tabledoc(doc,rows):
 t=doc.add_table(rows=0,cols=len(rows[0]));t.style='Table Grid'
 for idx,r in enumerate(rows):
  c=t.add_row().cells
  for j,v in enumerate(r):
   c[j].text=str(v)
   if idx==0:
    for run in c[j].paragraphs[0].runs:run.bold=True
 return t
def link(p,label,url):
 rel=p.part.relate_to(url,RT.HYPERLINK,is_external=True); a=OxmlElement('w:hyperlink');a.set(qn('r:id'),rel);r=OxmlElement('w:r');rp=OxmlElement('w:rPr');u=OxmlElement('w:u');u.set(qn('w:val'),'single');rp.append(u);r.append(rp);t=OxmlElement('w:t');t.text=label;r.append(t);a.append(r);p._p.append(a)
def docx(i,pagebreak=False,images=()):
 s=S[str(i)];doc=Document();sec=doc.sections[0];sec.page_width=Mm(210);sec.page_height=Mm(297);sec.top_margin=Mm(19);sec.bottom_margin=Mm(19);sec.left_margin=Mm(20);sec.right_margin=Mm(20)
 if i==7:sec.top_margin=Mm(15);sec.bottom_margin=Mm(15)
 for name in ['Normal','Title','Heading 1','Heading 2','Caption']:
  st=doc.styles[name];st.font.name='Noto Sans CJK JP';st.font.size=Pt((10 if i==7 else 11) if name=='Normal' else 16 if name=='Title' else 13)
  st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Noto Sans CJK JP')
  st.paragraph_format.space_after=Pt(5)
 doc.add_heading(s['title'],0);doc.add_paragraph('情報入門2027 第'+str(i)+'回　別題材の完成見本（提出不可）')
 for j,(title,text) in enumerate(s['sections']):
  if pagebreak and j==1:doc.add_page_break()
  doc.add_heading(title,1);doc.add_paragraph(text)
 for path,cap in images:
  doc.add_picture(str(P/path),width=Mm(50 if i==7 else 100 if i==14 else 60 if len(images)>1 else 70));doc.add_paragraph(cap,style='Caption')
 for rows in s['tables']:tabledoc(doc,rows)
 doc.add_heading('出典',1)
 for label,url in s['sources']:link(doc.add_paragraph(),label,url)
 if pagebreak:
  p=sec.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'PAGE');p._p.append(f)
 doc.core_properties.author='情報入門 教材用';doc.core_properties.title=s['title'];doc.save(D/f'week{i:02}-example.docx')
# 1 official notice
compare=[['確認項目','資料の値','自分の回答','比較回答','一致・不一致','根拠'],
 ['休館','2026/12/28〜2027/1/4','12/28〜1/4','12/28〜1/3','不一致','公式の休館期間は1/4まで'],
 ['東京本館・関西館の年内発送申込到着期限','2026/12/20','12/20','12/20','一致','郵送貸出しの東京本館・関西館の期限'],
 ['子ども図書館の年内発送申込到着期限','2026/12/18','12/18','12/20','不一致','施設によって期限が異なる']]
E(1,'国立国会図書館の年末年始案内を比較',[['判断','期間と施設を区別し、公式通知の3か所と照合した。比較回答は教材の練習例でAI出力ではない。'],['受講確認メール','Excelにはメール本文を入れません。大学メールから担当教員へ送信する操作は上のチュートリアルで確認してください。見本の題材についてメールを送る必要はありません。']], [compare], [['国立国会図書館 2026年年末年始利用案内',NDL]],files(1,('比較用の別データ','notice-example.txt')))
(D/'notice-example.txt').write_text('国立国会図書館の公式通知（要約）\n'+ '\n'.join(f'{r[0]}: {r[1]}' for r in compare[1:])+'\n出典 '+NDL,encoding='utf-8')
book(1,[sh('比較表',compare+[[],['出典',NDL],['通知更新日','2026/12/08'],['比較方法','教材の比較回答']])])
# 2
E(2,'図書館の休館案内メール',[['改善前','年末年始に図書館が閉まります。必要な方はお早めに。'],['改善後','件名：年末年始の国立国会図書館利用について（練習）。図書館利用予定の皆様、東京本館・関西館・国際子ども図書館は2026年12月28日から2027年1月4日まで休館となります。郵送による図書館間貸出しの年内発送分は、東京本館・関西館には12月20日まで、国際子ども図書館には12月18日までに申込みが到着する必要があります。利用予定に合わせてご確認ください。署名：練習用学生。'],['改善理由・操作記録','受け手が判断できる期限と施設を追加した。添付：notice-example.txt（通知要約）。Cc/Bccなし。実際の送信・宛先入力は行わない。']],[],[['国立国会図書館 年末年始の利用案内',NDL]],files(2,('添付の別データ','notice-example.txt')))
# 3 use 6 different factual files (3 datasets plus separate source records)
for n in ['airquality','Titanic','faithful']:
 rows=list(csv.reader((P/(n+'.csv')).open()))
 csvwrite('practice-'+n+'.csv',rows[:11] if n!='Titanic' else rows)
for n,t,url in [('library','国立国会図書館の休館案内',NDL),('earthrise','NASA Apollo 8の地球の出',EARTH),('rights','世界人権宣言第3条',UN)]:
 (D/f'practice-{n}.txt').write_text(t+'\n'+url,encoding='utf-8')
names=['practice-airquality.csv','practice-Titanic.csv','practice-faithful.csv','practice-library.txt','practice-earthrise.txt','practice-rights.txt']
# Reproducible machine timing, not a student speed benchmark.
log=[['検索対象','方法','秒（プログラム操作実測）','最初の結果','パス']]
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)
 for n in names:
  a=p/'階層'/('資料' if n.endswith('.txt') else 'データ')/n;b=p/'名前検索'/n
  for f in [a,b]:f.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(D/n,f)
 for n in names[:2]+names[3:4]:
  for method in ['階層','名前検索']:
   t=time.perf_counter()
   f=(p/'階層'/('資料' if n.endswith('.txt') else 'データ')/n) if method=='階層' else next((p/'名前検索').glob(n))
   f.read_bytes();ms=time.perf_counter()-t;log.append([n,method,round(ms,6),'正',str(f.relative_to(p))])
E(3,'別の公開資料6点の整理・検索',[['構造','階層／資料：library、earthrise、rightsの各TXT。階層／データ：airquality、Titanic、faithfulの各CSV。名前検索には6点を同じフォルダーに置く。'],['測定条件と限界','実ファイルのプログラムによる取得・読み込み時間を実測した例。学生のマウス操作の成績や時間ではなく、値をまねしない。学生は自分のストップウォッチ実測を記録。URLはWeb上の場所、保存パスは自分の端末の場所、共有範囲はアクセス権限。']], [log], [['R datasets',RD],['国立国会図書館',NDL],['NASA',EARTH],['国連',UN]],files(3,*[(n,n) for n in names]))
book(3,[sh('検索記録',log),sh('構造',[['フォルダー','ファイル']]+[[('階層/資料' if n.endswith('.txt') else '階層/データ'),n] for n in names]+[['名前検索',n] for n in names]),sh('測定条件',[['方法','実ファイルのプログラムによる操作実測。学生は自分の操作を計時する。']])])
# 4
E(4,'世界人権宣言 第3条の翻訳比較',[['原文','Everyone has the right to life, liberty and security of person.'],['公式仮訳','すべて人は、生命、自由及び身体の安全に対する権利を有する。'],['自分の訳（例）','誰もが生きること、自由であること、身体が安全であることについて権利を持つ。'],['比較と判断','lifeは生命、libertyは自由、security of personは身体の安全という意味を保持する。「安全保障」だと個人の身体の安全という意味からずれる。公式仮訳は法律文として簡潔。AIは使わず別案と比較した。']],[],[['国連 原文',UN],['外務省 仮訳',MOFA]],files(4))
# 5
E(5,'Apollo 8の地球の出と2012年の観測合成',[['判定','写真の内容のみから撮影日時・合成の有無は断定できない。原記録と照合する。']],[[['項目','Apollo 8','Suomi NPP 2012','判断根拠'],['撮影・観測','1968年12月24日','2012年1月（4軌道）','NASA記録'],['作成','宇宙船からの撮影','VIIRS観測の合成・球面投影','公開説明'],['観察','月の地平線と地球','北米付近の陸地・雲','画面に見えるもの'],['不明','撮影条件の詳細','個々の画素の観測時刻','画像のみでは不明']]], [['NASA / Bill Anders Earthrise',EARTH],['NASA / NOAA / GSFC / Suomi NPP / VIIRS / Norman Kuring',NPP]],files(5))
# 6
diff=76285-61259;ratio=76285/61259
E(6,'ドイツと韓国の平均年間賃金を比較',[['観察された事実',f'2025年平均年間賃金（PPP、2025年価格、米ドル）：ドイツ76,285、韓国61,259。ドイツ−韓国は{diff:,}ドル、ドイツ÷韓国は{ratio:.2f}倍。平均であり個人の給与ではない。'],['仮説と検証','仮説1：韓国のAI導入で相対生産性が上がり、賃金に配分されれば差は縮む。生産性、AI用途、実質賃金を追跡し、増産が賃金に反映されないなら説明を修正する。\n仮説2：利益配分やドイツの生産性も変わると差は縮まない。両国の労働分配率と賃金推移を観察し、韓国の相対賃金が継続して上がるなら修正する。横断面だけでは因果不明。']],[],[['OECD 平均年間賃金（教材の別国2行）',OECD]],files(6))
# 7
E(7,'公開用資料の下書き：Apollo 8の地球の出',[['説明','月を周回中のApollo 8から撮影された地球の出。NASA/Bill Anders、1968年12月24日。原画像を縮小表示した。公開は行わない。']],[[['監査項目','判断','根拠'],['制作元','可','NASA、作品番号AS08-14-2383'],['利用条件','仮可','教育目的、NASA/Bill Andersを表示。第三者の権利・推奨の誤認を避け、公開前に原規定再確認'],['公開先','保留','仮に授業内のみ、自分の保存領域。外部公開しない'],['個人情報','本文なし','文書プロパティは利用端末で検査'],['加工','縮小のみ','撮影内容を改変しない']]], [['NASA Earthrise',EARTH],['NASA利用条件',NASA]],files(7))
air=read('airquality')
# 8
jun=[r for r in air if r['Month']=='6']
weather=[['date','Temp_F','Wind_mph','Solar_R_langley','Ozone_ppb']]+[[f'1973-06-{int(x["Day"]):02}',num(x['Temp']),num(x['Wind']),num(x['Solar.R']),num(x['Ozone'])] for x in jun]
dictionary=[['列名','型','単位','意味'],['date','日付','日','観測日'],['Temp_F','数値','華氏','気温'],['Wind_mph','数値','mph','風速'],['Solar_R_langley','数値/NA','langley','日射'],['Ozone_ppb','数値/NA','ppb','オゾン']]
trans=[['date','Temp_F','Wind_mph']]+[r[:3] for r in weather[1:4]]
csvwrite('weather-example.csv',weather);csvwrite('weather-example-transcribed.csv',trans)
E(8,'ニューヨーク1973年6月の観測値',[['記録','30日の観測値、5列。欠損はNAで0ではない。6/1〜6/3の日付・気温・風速を別CSVに転記し原データ照合。これは札幌課題の入力フォームとは別の練習データ。降水量や体感は不明。']],[dictionary,trans],[['R datasets airquality (NY 1973)',R+'airquality.html'],['CSVの配布元',RD]],files(8,('別データ（6月）','weather-example.csv'),('3行転記の見本','weather-example-transcribed.csv')))
book(8,[sh('原データ',weather),sh('データ辞書',dictionary),sh('転記と照合',trans+[[],['照合結果','3件すべて原データと一致']])])
# 9
jobhead=['機関','職種','記載の要約','Excel技能','生成AI技能','根拠','出典']
jobrows=[jobhead,*JOBS]
onet=[['技能','割合%'],['Microsoft Office',22],['Microsoft Excel',19],['Microsoft Outlook',12],['Microsoft Word',8]]
jcounts=[['分類','Excel技能','生成AI技能'],['必須',3,0],['歓迎',0,0],['不明',0,0],['記載なし',0,3],['合計',3,3]]
csvwrite('jobs-example.csv',[jobhead[:3]+['出典']]+[[*r[:3],r[-1]] for r in JOBS])
E(9,'別の国内求人3件と米国一般事務職の記載率',[['米国の比較','O*NET Office Clerks, General（43-9061.00）、2023/7/1〜2024/6/30の保存された集計。国内3件は2026年募集要項から選んだ例。国・職種・時期・標本が異なるので比較から日本全体の必須率は推定できない。'],['分類','記載なしは不要という意味ではない。不明を優先する規則で、掲載範囲の応募資格を分類した。']],[onet,[['機関','Excel','生成AI','根拠']]+[[r[0],r[3],r[4],r[5]] for r in JOBS],jcounts],[['O*NET 43-9061.00（過去集計）','https://www.onetonline.org/link/hot_tech/43-9061.00']]+[[r[0],r[-1]] for r in JOBS],files(9,('別の求人要約CSV','jobs-example.csv')))
book(9,[sh('米国記載率',onet),sh('国内求人',jobrows),sh('分類件数',jcounts)])
# 10
a=[r for r in air if r['Month']=='5' and int(r['Day'])>=22]
raw=[['day','Ozone_ppb','Solar_R_langley','Wind_mph','Temp_F']]+[[num(r[k]) for k in ['Day','Ozone','Solar.R','Wind','Temp']] for r in a]
form={}
for j in range(2,12):form[f'F{j}']=f'=(E{j}-32)*5/9';form[f'G{j}']=f'=IF(B{j}="NA",0,B{j})'
form.update({'J2':'=COUNT(B2:B11)','J3':'=COUNTA(B2:B11)','J4':'=AVERAGE(B2:B11)','J5':'=AVERAGE(G2:G11)','J6':'=J4-J5'})
audit=[['確認項目','判断','根拠'],['欠損','0置換は別条件','有効7件、全10件'],['単位','華氏→摂氏','(73−32)×5/9=22.78℃（5/22）'],['日付','重複なし','5/22〜5/31'],['分母','観測値のみと全件','7件と10件']]
csvwrite('airquality-example.csv',raw)
E(10,'大気データの別期間・欠損処理',[['結果','1973年5月22〜31日の10日間。オゾンの観測値7件、合計267。観測値のみの平均38.142857 ppb、NAを0に仮置換すると26.7 ppb。差11.442857 ppb。原データを残す。']],[audit],[['R datasets airquality',R+'airquality.html'],['CSV配布元',RD]],files(10,('別データ5月22〜31日','airquality-example.csv')))
book(10,[sh('原データ',raw),sh('加工',[raw[0]+['Temp_C','Ozone_0']]+[r+[None,None] for r in raw[1:]],form,extra={'I1':'集計','J1':'値','I2':'観測数','I3':'全件数','I4':'観測平均','I5':'0置換平均','I6':'差'}),sh('監査記録',audit)])
# 11
car=read('mtcars');cars=[['車種','燃費（mpg）']]+[[x['rownames'],float(x['mpg'])] for x in car if x['rownames'] in ['Mazda RX4','Datsun 710']]
weather11=[['観測日','気温°F','風速mph']]+[[r[0],r[1],r[2]] for r in weather[1:11]]
csvwrite('cars-example.csv',cars);csvwrite('weather-chart-example.csv',weather11)
E(11,'車の燃費比較とニューヨークの気温・風速',[['棒グラフ','Mazda RX4は21.0 mpg、Datsun 710は22.8 mpg。0からの軸では比1.086、20からの軸では表示区間1.0対2.8（2.8倍）。同じ値でも印象が変わる。'],['複合グラフ','1973/6/1〜10の気温°Fと風速mph。左軸は気温、右軸は風速。単位が異なるので値の直接比較はしない。']], [cars,weather11], [['R datasets mtcars',R+'mtcars.html'],['R datasets airquality',R+'airquality.html']],files(11,('燃費の別データ','cars-example.csv'),('気象図用の別データ','weather-chart-example.csv')))
book(11,[sh('棒グラフ',cars,charts=[{'type':'bar','range':'A1:B3','title':'燃費 mpg（0〜30）','min':0,'max':30,'pos':['D2','J14']},{'type':'bar','range':'A1:B3','title':'燃費 mpg（20〜30、軸切断）','min':20,'max':30,'pos':['D16','J28']}]),sh('複合グラフ',weather11,charts=[{'type':'combo','range':'A1:C11','title':'気温°F / 風速mph（別軸）','pos':['E2','P17']}])])
# 12 real Titanic data, sample weighted rates
ti=read('Titanic');trows=[['Class','Sex','Age','Survived','Freq']]+[[x[k] if k!='Freq' else int(x[k]) for k in ['Class','Sex','Age','Survived','Freq']] for x in ti]
classes=['1st','2nd','3rd','Crew']
tally=[]
for cl in classes:
 a=[]
 for sx in ['Male','Female']:
  for y in ['Yes','No']:a.append(sum(int(x['Freq']) for x in ti if x['Class']==cl and x['Sex']==sx and x['Survived']==y))
 tally.append([cl,*a])
tcalc=[['Class','男性生存','男性非生存','女性生存','女性非生存','男性率','女性率']]+[r+[None,None] for r in tally]+[['全体',None,None,None,None,None,None]]
ff={}
for j in range(2,7):ff['F'+str(j)]=f'=B{j}/(B{j}+C{j})';ff['G'+str(j)]=f'=D{j}/(D{j}+E{j})'
for c in 'BCDE':ff[c+'6']=f'=SUM({c}2:{c}5)'
ff.update({'K2':'=$J$2*F2+(1-$J$2)*F4','L2':'=$J$2*G2+(1-$J$2)*G4','K3':'=$J$3*F2+(1-$J$3)*F4','L3':'=$J$3*G2+(1-$J$3)*G4'})
def rates(r):return [round(r[1]/(r[1]+r[2])*100,1),round(r[3]/(r[3]+r[4])*100,1)]
total=['全体',*[sum(r[j] for r in tally) for j in range(1,5)]]
rtable=[['船室区分','男性生存率%','女性生存率%']]+[[r[0],*rates(r)] for r in tally+[total]]
csvwrite('titanic-example.csv',trows)
E(12,'Titanicの公開集計：船室区分別の生存率',[['集計','行＝Class、列＝Sex→Survived、値＝Freqの合計。Ageは集約する。生存者数÷全人数で計算。'],['構成比の変更','1等・3等の生存率を固定し、両性の構成比を50:50、25:75にそろえる。今回は逆転が起きることを前提としない。観察された集計と仮定を区別する。集計から原因は断定できない。']],[rtable],[['R datasets Titanic',R+'Titanic.html'],['CSV配布元',RD]],files(12,('別の集計データ','titanic-example.csv')))
book(12,[sh('原データ',trows),sh('集計',tcalc,ff,extra={'J1':'1等割合','K1':'男性率','L1':'女性率','J2':0.5,'J3':0.25})],pivot=True)
# 13
sent=['親譲りの無鉄砲で小供の時から損ばかりしている。','新築の二階から首を出していたら、同級生の一人が冗談に、いくら威張っても、そこから飛び降りる事は出来まい。','小使に負ぶさって帰って来た時、おやじが大きな眼をして二階ぐらいから飛び降りて腰を抜かす奴があるかと云ったから、この次は抜かさずに飛んで見せますと答えた。']
human=[[1,0,0],[1,1,1],[1,1,1]]
cl=[['文番号','原文','語り手（自分）','他の人物（自分）','場所（自分）','おれ（文字列）','同級生（文字列）','二階（文字列）','根拠']]+[[j+1,x,*human[j],None,None,None,['省略された主語','語り手・同級生・二階','語り手・小使・父・二階'][j]] for j,x in enumerate(sent)]
f={}
for j in range(2,5):
 for col,word in [('F','おれ'),('G','同級生'),('H','二階')]:f[col+str(j)]=f'=IF(COUNTIF(B{j},"*{word}*")>0,1,0)'
f['K2']='=COUNTA(A2:A4)'
for j,col in enumerate('CDEFGH',2):f[f'L{j}']=f'=COUNTIF({col}2:{col}4,1)';f[f'M{j}']=f'=L{j}/$K$2'
csvwrite('botchan-example.csv',[['文番号','原文']]+[[i+1,s] for i,s in enumerate(sent)])
E(13,'坊っちゃんの冒頭の複数ラベル分類（抜粋3文）',[['判定ルール','文脈型は省略された語り手も含む。語り手3文、他の人物2文、場所2文。文字列型は「おれ」「同級生」「二階」の有無を数えると0・1・2文。違いは意味と文字列の操作的定義が異なるため。'],['変更テスト','第1文の語り手を1→0と仮変更すると語り手3→2文、100→66.7%。元に戻す。分母の絶対参照$K$2は3文を固定。']],[ [['分類','文脈型の件数','文字列型の件数'],['語り手',3,0],['他の人物',2,1],['場所',2,2]] ],[['青空文庫 夏目漱石『坊っちゃん』（ルビ除去、抜粋）',AO]],files(13,('原文の別データ','botchan-example.csv')))
book(13,[sh('分類',cl,f,extra={'K1':'文数','L1':'件数','M1':'比率','N1':'分類','N2':'自分：語り手','N3':'自分：他の人物','N4':'自分：場所','N5':'比較：おれ','N6':'比較：同級生','N7':'比較：二階'})])
# 14 faithful data
fa=read('faithful')[:20]
faith=[['観測番号','噴出時間（分）','待ち時間（分）']]+[[int(x['rownames']),float(x['eruptions']),int(x['waiting'])] for x in fa]
csvwrite('faithful-example.csv',faith)
E(14,'間欠泉の次の噴出までの待ち時間',[['問い・データ','Old Faithful（R datasets faithful）の先頭20観測を使い、次の噴出までの待ち時間が65分未満の日数ではなく観測回数を数える。'],['方法と結果','待ち時間C2:C21を固定し、閾値を65分から75分に変更した。65分未満9回、75分未満10回。1回増えた。=COUNTIF(原データ!$C$2:$C$21,"<"&A2) をコピーした。'],['限界・確認','20観測の抜粋であり将来の待ち時間を予測しない。境界と単位を固定し、元データを手で数えて照合した。AI利用の有無：この例は教材作成者の計算例であり学生のAI使用記録ではない。']],[ [['閾値（未満）','該当回数'],[65,9],[75,10]] ],[['R datasets faithful',R+'faithful.html'],['CSV配布元',RD]],files(14,('完成見本の計算ブック','week14-example.xlsx'),('別の観測データ','faithful-example.csv')))
book(14,[sh('原データ',faith),sh('分析',[['閾値（分）','該当回数'],[65,None],[75,None]],{'B2':'=COUNTIF(原データ!$C$2:$C$21,"<"&A2)','B3':'=COUNTIF(原データ!$C$2:$C$21,"<"&A3)'},charts=[{'type':'bar','range':'A1:B3','title':'条件変更と観測回数','min':0,'max':20,'pos':['D2','K14']}])])
# Write content & spreadsheet intermediate
Path('example_content.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf-8')
Path('example_workbooks.json').write_text(json.dumps(W,ensure_ascii=False,indent=2),encoding='utf-8')
for i in [2,4,5,6,7,14]:
 imgs=[('earth-small.jpg','NASA/Bill Anders：1968/12/24 Earthrise'),('npp-small.jpg','NASA/NOAA/GSFC/Suomi NPP/VIIRS/Norman Kuring：2012年1月合成')] if i==5 else [('earth-small.jpg','NASA/Bill Anders AS08-14-2383（縮小表示）')] if i==7 else [('faithful-chart.png','待ち時間の閾値別該当回数（R datasets faithful、先頭20観測）')] if i==14 else []
 docx(i,pagebreak=i==6,images=imgs)
print('Generated',len(S),'HTML examples',len(W),'workbook specs, 6 documents')
