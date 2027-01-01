"""Source-based teaching material, transcribed 2026-12-28. No invented observations."""
import csv
from pathlib import Path
from html import escape as h
from figures import fig, table, bars, node, arrow, flow, grid, split, example, doc
DATE='2026-12-28'
NOTICE='https://www.hokusei.ac.jp/news/274937/'
NOTICE_METHOD='https://www.hokusei.ac.jp/news/275566/'
NOTICE_METHOD_SUMMARY='2026年12月14日の暫定案内：卒業生等は教育支援課（証明書担当、011-891-2731）へ電話し、本人確認・説明を受けた後、電話で案内された宛先へメールで申請する。年内発送を保証する申込期限は記載されていない。12月22日以降（22日当日を含む）の申込みは翌年1月6日以降の発送となる場合がある。22日までに申請すれば年内発送されるという意味ではない。授業用の当時の案内であり、実際の申請・電話は行わない。'
REPO='https://github.com/aonoa68/joho-nyumon-2027/tree/a6b45f2faff17b047629684862db546ec190c4ab'
SYNC='https://support.microsoft.com/ja-jp/onedrive/sync-your-computer-s-files-and-folders-with-onedrive'
SHARE='https://support.microsoft.com/ja-jp/onedrive/share-files-and-folders-in-microsoft-onedrive'
UN='https://www.un.org/about-us/universal-declaration-of-human-rights'
MOFA='https://www.mofa.go.jp/Mofaj/Gaiko/udhr/1b_001.html'
NASA='https://esrs.jsc.nasa.gov/SearchPhotos/photo.pl?frame=22727&mission=AS17&roll=148'
PHOTO='https://esrs.jsc.nasa.gov/DatabaseImages/EFS/lowres/AS17/AS17-148-22727.JPG'
NASA_DATE='https://science.nasa.gov/resource/the-blue-marble/'
NASA_COMPOSITE='https://svs.gsfc.nasa.gov/hyperwall/index/data/a030000/a030600/a030614/blue_marble_modis_north_america_caption.txt.html'
NASA_IMAGE_PAGE='https://science.nasa.gov/resource/blue-marble-2002/'
NASA_PERIOD='陸域・沿岸海域は2001年6〜9月の観測、雲は2日分のMODIS画像の合成。2002年は画像の公開年。'
COMPOSITE_IMG='https://assets.science.nasa.gov/dynamicimage/assets/science/psd/solar/2023/09/1/1-bluemarble_west-1.jpg?fit=clip&h=150&w=150'
NASA_USE='https://www.nasa.gov/nasa-brand-center/images-and-media/'
LOCAL_PHOTO='assets/nasa/apollo17-as17-148-22727.jpg'
LOCAL_COMPOSITE='assets/nasa/blue-marble-2002.jpg'
COMPOSITE_SOURCE_600='https://assets.science.nasa.gov/dynamicimage/assets/science/psd/solar/2023/09/1/1-bluemarble_west-1.jpg?fit=clip&h=600&w=600'
PPC='https://www.ppc.go.jp/personalinfo/faq/kojin/'
OECD='https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ELS.SAE&df%5Bds%5D=DisseminateFinalDMZ&df%5Bid%5D=DSD_EARNINGS%40AV_AN_WAGE&df%5Bvs%5D=1.0&dq=..USD_PPP..Q..&pd=2025%2C2025&to%5BTIME_PERIOD%5D=false&vw=tb'
USA='https://data-explorer.oecd.org/vis?df%5Bag%5D=OECD.ELS.SAE&df%5Bds%5D=DisseminateFinalDMZ&df%5Bid%5D=DSD_EARNINGS%40AV_AN_WAGE&df%5Bvs%5D=1.0&dq=AUS%2BUSA..USD_PPP....&ly%5Brw%5D=REF_AREA&pd=2025%2C2025&to%5BTIME_PERIOD%5D=false&vw=tb'
OECD_DEF='https://www.oecd.org/en/data/indicators/average-annual-wages.html'
JMA='https://www.data.jma.go.jp/stats/etrn/view/daily_s1.php?prec_no=14&block_no=47412&year=2025&month=1&day=&view='
JMA_USE='https://www.jma.go.jp/jma/kishou/info/coment.html'
ONET='https://www.onetonline.org/link/hot_tech/43-9021.00'
AIR='https://www.stat.ethz.ch/R-manual/R-devel/RHOME/library/datasets/html/airquality.html'
AIR_ROWS='https://stat133.berkeley.edu/spring-2024/slides/stat133-01-objs4-data-frames.pdf#page=25'
UCB='https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/UCBAdmissions.html'
UCB_ROWS='https://cran.rstudio.com/web/packages/vcdinteractive/vignettes/ucb-admissions.html'
CAT='https://www.aozora.gr.jp/cards/000148/files/789_14547.html'
NDL='https://www.ndl.go.jp/library/news/261208_01'
MTCARS='https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/mtcars.html'
RDATA='https://vincentarelbundock.github.io/Rdatasets/'
EARTHRISE='https://science.nasa.gov/resource/apollo-8s-iconic-earthrise/'
SUOMI='https://science.nasa.gov/resource/earth-by-suomi-npp/'
ONET_CLERK='https://www.onetonline.org/link/hot_tech/43-9061.00'
KITAMI='https://www.kitami-it.ac.jp/universityoverview/saiyou/'
KYUDAI='https://www.hosp.kyushu-u.ac.jp/recruit/detail/890/'
IMR='https://www.imr.tohoku.ac.jp/ja/news/open_position/detail---id-856.html'
TITANIC='https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Titanic.html'
BOTCHAN='https://www.aozora.gr.jp/cards/000148/files/752_14964.html'
FAITHFUL='https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/faithful.html'
weather=[line.split(',') for line in '''-2.4,1.4,-4.6,3.5
-3.5,-0.1,-6.7,0.0
-4.7,-1.7,-7.6,3.5
-4.2,-2.0,-7.2,0.0
-3.6,-1.5,-6.4,0.5
0.2,3.2,-3.4,4.5
0.4,1.8,-1.3,2.5
-1.9,0.3,-3.5,2.5
-2.6,-0.1,-3.8,0.5
-1.6,1.8,-4.6,0.0
-1.6,0.0,-3.6,1.0
-1.3,1.5,-3.8,0.0
-1.1,1.7,-3.8,0.5
-0.1,4.3,-3.0,0.5
-4.3,-2.4,-6.0,0.0
-4.3,-2.4,-7.1,0.0
-4.8,-3.2,-5.9,5.5
-3.9,-0.2,-7.0,--
-1.6,3.3,-8.5,0.5
2.6,5.4,0.5,0.5
-0.4,1.6,-2.5,0.0
1.3,5.1,-2.3,0.0
2.0,4.0,0.3,0.0
1.5,2.8,0.5,2.5
2.3,4.6,0.1,0.5
0.3,3.6,-2.7,--
-0.3,4.0,-4.3,--
0.3,3.3,-2.6,0.0
-0.2,2.1,-2.6,11.5
-0.4,2.4,-1.7,18.5
-0.7,1.8,-1.9,9.5'''.splitlines()]
wages=[('日本',50183),('韓国',61259),('ドイツ',76285),('米国',86977)]
skills=[('Microsoft Excel',25),('Microsoft Office software',18),('Microsoft Outlook',10),('Microsoft Word',5)]
air=[line.split(',') for line in '''41,190,7.4,67
36,118,8.0,72
12,149,12.6,74
18,313,11.5,62
NA,NA,14.3,56
28,NA,14.9,66
23,299,8.6,65
19,99,13.8,59
8,19,20.1,61
NA,194,8.6,69'''.splitlines()]
ucb=[('A',512,313,89,19),('B',353,207,17,8),('C',120,205,202,391),('D',138,279,131,244),('E',53,138,94,299),('F',22,351,24,317)]
sentences=['吾輩は猫である。','名前はまだ無い。','どこで生れたかとんと見当がつかぬ。','何でも薄暗いじめじめした所でニャーニャー泣いていた事だけは記憶している。','吾輩はここで始めて人間というものを見た。','しかもあとで聞くとそれは書生という人間中で一番獰悪な種族であったそうだ。','この書生というのは時々我々を捕えて煮て食うという話である。','しかしその当時は何という考もなかったから別段恐しいとも思わなかった。']
notice_rows=[('証明書の年内発送','2026/12/22まで'),('問い合わせ・申請受付の年内終了','2026/12/24 17:00'),('問い合わせ・申請受付の年始再開','2027/1/6 13:00')]
en='All human beings are born free and equal in dignity and rights.'
ja='すべての人間は、生れながらにして自由であり、かつ、尊厳と権利とについて平等である。'
paths=['README.md','build.py','figures.py','lessons.py','docs/index.html','docs/week05.html','docs/assets/style.css','docs/assets/main.js','docs/data/sapporo-weather.csv']
def write_data():
    d=Path('docs/data');d.mkdir(exist_ok=True)
    # Delete obsolete generated exercise files only, not unrelated files.
    for name in ['jobs.csv','simpson.csv','festival.csv','notice.txt','doc-audit.txt','audit.csv','reviews.csv','file-exercise.txt','weather.csv']:
        (d/name).unlink(missing_ok=True)
    def put(name,header,rows):
        with (d/name).open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(rows)
    put('sapporo-weather.csv',['date','mean_C','max_C','min_C','precip_mm_original'],[[f'2025-01-{i:02}',*r] for i,r in enumerate(weather,1)])
    put('oecd-wages.csv',['country','year','annual_wage_USD_PPP_2025'],[[n,2025,v] for n,v in wages])
    put('onet-skills.csv',['occupation','period_start','period_end','skill','percent_of_unique_postings'],[['Data Entry Keyers','2025-07-01','2026-06-30',n,v] for n,v in skills])
    put('airquality-may.csv',['day','Ozone_ppb','Solar_R_langley','Wind_mph','Temp_F'],[[i,*r] for i,r in enumerate(air,1)])
    put('berkeley-admissions.csv',['department','gender','outcome','count'],[[d,g,o,n] for d,ma,mr,fa,fr in ucb for g,o,n in [('Male','Admitted',ma),('Male','Rejected',mr),('Female','Admitted',fa),('Female','Rejected',fr)]])
    put('souseki-excerpt.csv',['sentence_id','text'],enumerate(sentences,1))
    (d/'university-notice.txt').write_text('北星学園大学の公式通知（2026-12-21更新）の要約。過去の案内です。\n'+''.join(k+'：'+v+'\n' for k,v in notice_rows)+'年内発送の時点を過ぎると、発送が1/6以降になる場合がある。\n'+NOTICE_METHOD_SUMMARY+'\n年末年始の通知：'+NOTICE+'\n暫定申請方法：'+NOTICE_METHOD+'\n確認日：'+DATE+'\n',encoding='utf-8')
    (d/'repo-files.txt').write_text('2027年度教材リポジトリの実資料版のスナップショットから抜粋。\n'+REPO+'\n'+'\n'.join(paths)+'\n',encoding='utf-8')
    (d/'udhr.txt').write_text('世界人権宣言 第1条 第1文（1948年）\n'+en+'\n'+ja+'\n原文：'+UN+'\n和訳（外務省仮訳）：'+MOFA+'\n',encoding='utf-8')
    (d/'photo-record.txt').write_text('NASA アポロ17号撮影記録\nAS17-148-22727 / 1972-12-07\n資料：'+NASA+'\n撮影日の確認：'+NASA_DATE+'\n比較画像の観測・作成記録：'+NASA_COMPOSITE+'\n'+NASA_PERIOD+'\n画像掲載ページ：'+NASA_IMAGE_PAGE+'\n画像：'+PHOTO+'\n利用条件：'+NASA_USE+'\n出典表記：NASA\n',encoding='utf-8')
    (d/'sources.txt').write_text('\n'.join(f'{name}\n{url}\n{note}\n' for i in range(1,15) for name,url,note in SOURCES[i]),encoding='utf-8')

SOURCES={
1:[('北星学園大学・証明書発行業務の休止',NOTICE,'2026年12月21日更新の通知の要約。年末年始の休止期間に関する案内であり、現在の手続きには使わない。'),('国立国会図書館：2026年年末年始の利用案内',NDL,'完成見本の題材。第2回の練習メール、第3回の資料整理でも同じ通知を使う。')],
2:[('北星学園大学・証明書発行業務の休止',NOTICE,'当時の日時を参照して練習用メールを作成する。実際には送信しない。'),('北星学園大学・暫定申請方法',NOTICE_METHOD,'2026年12月14日の案内。卒業生等の申請方法と連絡先。')],
3:[('教材のGitHubファイル一覧（実資料版）',REPO,'2026/12/28の実資料版コミットを固定。ファイル例は実在する公開パスから抜粋。'),('Microsoft：OneDriveの同期',SYNC,'製品の公式説明。'),('Microsoft：共有',SHARE,'共有・アクセス権の公式説明。'),('Rdatasets：Rの標準データセットのCSV配布元',RDATA,'完成見本で使うTXT・CSVの取得元。第8・10・12・14回の見本でも同じ配布元を使う。')],
4:[('国際連合：世界人権宣言',UN,'1948年の第1条第1文。英語原文。'),('外務省：世界人権宣言（仮訳文）',MOFA,'日本語の仮訳。唯一の正解訳ではない。')],
5:[('NASA：Apollo 17画像アーカイブ',NASA,'フレームAS17-148-22727。画像番号と画像を照合。'),('NASA Science：撮影日',NASA_DATE,'1972/12/7、フレームIDも一致。'),('NASA：Blue Marble 2002',NASA_COMPOSITE,'陸域・沿岸海域は2001年6〜9月、雲は2日分のMODIS画像を合成。2002年は公開年。'),('NASA：画像利用ガイドライン',NASA_USE,'教育目的での利用条件とNASAの出典表示を確認。'),('NASA：Apollo 8の地球の出',EARTHRISE,'完成見本の比較対象。1968年12月24日、Bill Anders撮影。第3・7回の見本でも同じ画像を使う。'),('NASA：Suomi NPPによる地球（2012年）',SUOMI,'完成見本の比較対象。VIIRS観測の合成・球面投影で、写真1枚ではない。')],
6:[('OECD：2025年平均年間賃金',OECD,'購買力平価換算、2025年価格の米ドル。国を選んだ抜粋。'),('OECD：米国の2025年値',USA,'同じ定義で米国の値を確認。'),('OECD：指標の定義',OECD_DEF,'雇用者の賃金をフルタイム換算。個人賃金やAIの因果効果ではない。')],
7:[('NASA：画像利用ガイドライン',NASA_USE,'実際の公開画像の利用条件を確認。'),('個人情報保護委員会：個人情報に関するFAQ',PPC,'公開前に取扱いを判断するための公式資料。特定の個人情報は教材に入れない。'),('NASA：画像記録',NASA,'第5回の画像を同じ来歴から監査。'),('NASA Science：撮影日',NASA_DATE,'1972/12/7。')],
8:[('気象庁：札幌の日別観測値（2025年1月）',JMA,'31日分の4変数を掲載値のまま転記。降水量の -- と 0.0 は原資料の表示を維持。'),('気象庁：コンテンツ利用について',JMA_USE,'出典表示・加工の明示。')],
9:[('O*NET OnLine：Data Entry Keyersの技能記載率',ONET,'米国全土、Lightcast求人データ、2025/7/1〜2026/6/30。4技能の抜粋。ページの更新で集計期間が変わる。'),('O*NET OnLine：Office Clerks, Generalの技能記載率',ONET_CLERK,'完成見本の比較対象。2023/7/1〜2024/6/30の保存された集計であり、第9回本体の43-9021.00とは職種も期間も違う。'),('北見工業大学：職員採用',KITAMI,'完成見本の国内求人3件のうち1件。2026年の募集要項から抜粋。'),('九州大学病院：職員募集',KYUDAI,'完成見本の国内求人3件のうち1件。'),('東北大学金属材料研究所：公募',IMR,'完成見本の国内求人3件のうち1件。')],
10:[('R datasets：airquality',AIR,'ニューヨーク、1973年5〜9月の観測。欠損NA、オゾンppb、風速mph、気温°F。'),('UC Berkeley授業資料：最初の10行',AIR_ROWS,'5/1〜5/10を転記。原記録の一部であり、全期間ではない。')],
11:[('OECD：2025年平均年間賃金',OECD,'PPP換算・2025年価格。'),('OECD：米国値',USA,'日本と同定義の米国値。'),('気象庁：札幌日別観測値',JMA,'2025年1月の実測値。0.0mmと -- の意味は原資料に記載。'),('R datasets：mtcars',MTCARS,'完成見本の燃費グラフの題材。1973〜74年型の車32台の記録。')],
12:[('R datasets：UCBAdmissions',UCB,'1973年、UC Berkeley大学院の6部門・4526応募記録の集計。'),('R vignette：24セルの元集計',UCB_ROWS,'性別・部門・合否別の人数を転記。性別の区分は1973年の元データの男女2分類に従う。'),('R datasets：Titanic',TITANIC,'完成見本の題材。船室区分・性別・年齢・生存の4元集計。')],
13:[('青空文庫：夏目漱石『吾輩は猫である』',CAT,'著作権保護期間満了の作品。冒頭8文をルビ除去して転記し、文番号を付与。'),('青空文庫：夏目漱石『坊っちゃん』',BOTCHAN,'完成見本の題材。著作権保護期間満了の作品。冒頭3文をルビ除去して抜粋。')],
14:[('気象庁：札幌日別観測値',JMA,'2025年1月の固定記録。将来の予報・個々の道路状況ではない。'),('OECD：賃金統計',OECD,'代替テーマ用の公開資料。'),('青空文庫：吾輩は猫である',CAT,'代替テーマ用の原文。'),('R datasets：faithful',FAITHFUL,'完成見本の題材。Old Faithful間欠泉の噴出時間と待ち時間。')]
}
def sources_html(i):
    return '<section class="primary-sources"><h2>一次資料・データの出典</h2><p>資料確認日：'+DATE+('（国​​内求人は2026-12-29）'.replace('​​','') if i==9 else '')+'。数値・文章は公開資料からの抜粋または転記です。加工・計算は明示しています。</p><ul class="resource-list">'+''.join(f'<li><a href="{h(url,quote=True)}">{h(name)}</a><p>{h(note)}</p></li>' for name,url,note in SOURCES[i])+'</ul></section>'
downloads={1:[('公式通知の要約','university-notice.txt')],2:[('公式通知の要約','university-notice.txt')],3:[('公開ファイル一覧','repo-files.txt')],4:[('世界人権宣言の対訳','udhr.txt')],5:[('NASA写真の来歴','photo-record.txt')],6:[('OECD平均年間賃金（4か国）','oecd-wages.csv')],7:[('NASA写真の来歴','photo-record.txt')],8:[('札幌2025年1月の日別観測値','sapporo-weather.csv')],9:[('O*NET求人の技能記載率','onet-skills.csv')],10:[('airquality 1973年5月1〜10日','airquality-may.csv')],11:[('札幌日別観測値','sapporo-weather.csv'),('OECD賃金','oecd-wages.csv')],12:[('Berkeley大学院入試の24セル集計','berkeley-admissions.csv')],13:[('吾輩は猫である：冒頭8文','souseki-excerpt.csv')],14:[('札幌の日別観測値','sapporo-weather.csv'),('OECD賃金','oecd-wages.csv'),('吾輩は猫である','souseki-excerpt.csv'),('データ出典一覧','sources.txt')]}
def apply_lessons(lessons):
    p={
    1:(2,'公式通知から年内発送・受付終了・再開日時を抽出。まず自力で、次にAIの回答を得て、原文と照合する。AIなしの場合は別の学生と比較する。','公式通知を自力とAI（または他者）で整理し、3項目の日時を照合する。どちらが誤読し、何を自分で確かめたか記録。'),
    2:(0,'実際の大学公式通知を読み、卒業生向け・窓口担当向けの練習用メールを作成する。','公式通知を根拠に証明書を必要とする卒業生へ案内する練習メールを作る。受付終了と発送期限を混同しない。文面を修正して理由を説明する。'),
    3:(0,'公開リポジトリのファイルと配布CSV等を取得し、フォルダ作成、保存、移動、コピー、削除、改名、拡張子を確認する。','実物の教材ファイルを二通りの整理規則で配置し、3件の検索時間・誤りを実測。公開URLと保存先、共有権限も区別する。'),
    4:(0,'世界人権宣言第1条の英語原文と外務省仮訳を読み、AI訳・自分の訳・公式仮訳を比較する。','第1条の第1文について自分の訳とAI訳（または他者訳）を公式仮訳と照合。dignity、rights、free の訳の選択が読者の理解に与える影響を1ページで説明する。'),
    5:(0,'NASAのアポロ17号写真と2002年公開の衛星観測合成画像を比較し、画像の見た目と来歴を区別する。','NASAの実写真と2002年公開の衛星観測合成画像をWordに挿入し、画像の特徴・撮影日または観測期間・作成方法・判断できない点を表にする。'),
    6:(0,'OECDの2025年平均年間賃金を日本・米国・韓国・ドイツで比較する。PPP換算の意味と定義を調べる。','OECD実測統計を引用した2ページの報告書を作る。日米賃金格差の大きさを示し、AI導入が格差を縮める／縮めない二仮説と検証に必要なデータを述べる。'),
    7:(0,'NASAの実写真とその利用ガイドライン、個人情報保護委員会の公開FAQを照合し、公開用資料の監査項目を作る。','NASA写真を掲載する公開用Word教材を作り、写真の出典・利用条件・公開範囲を監査する。個人情報を追加しない。判断根拠を記録する。'),
    8:(0,'気象庁の札幌観測値から3日分をページ内フォームに転記しCSV出力。原表と照合し、日付・数値・単位の意味を確認する。','札幌2025年1月の実データ31行・5列でExcel表を作り、変数・型・単位を明記。原資料の 0.0 と -- を区別し、観測していないものを挙げる。'),
    9:(0,'O*NETの実求人集計（Data Entry Keyers）をExcelで整理。さらに関心のある職種の公開求人を5件確認する。技能記載の有無を分類し、URLと確認日を記録。','米国の公開求人集計4技能を比較し、国内の公開求人5件におけるExcel・AI技能の記載を必須／歓迎／記載なし／不明に分類する。母集団・期間・地域が異なる点を説明する。'),
    10:(0,'1973年のニューヨーク大気観測の10日分をExcelで開き、欠損NA、物理単位、日付を確認。元データを保持したまま加工シートを作る。','実観測10日分を監査。オゾンの欠損を0に置換した場合と、観測値だけで平均した場合の差を再計算する。°Fから℃に変換し、観測値の削除は根拠を記録する。'),
    11:(2,'札幌2025年1月の観測値で気温と降水量の複合グラフを作成。単位・第2軸・原資料の記号処理を明示する。','OECD日米賃金を異なる縦軸で比較した2枚、札幌の気温・降水量の複合グラフを作成。原点・単位・降水量の記号処理が印象に与える影響を説明する。'),
    12:(0,'Berkeleyの1973年入試A・F部門だけの構成比シミュレーションで、全体の合格率の逆転を確認する。','6部門全体・部門別の合格率をピボット集計。A・F部門のみでも逆転することを確かめ、共通構成比で再計算する。入試差別の因果的結論とは区別する。'),
    13:(0,'『吾輩は猫である』冒頭8文を読み、猫・人間・場所の語や参照対象を自分とAI（または他者）で分類する。','原文の8文に複数ラベルを付け、COUNTIF等で出現文数・比率を自動集計。人間とAIまたは他者の分類差を1件説明し、判断基準と絶対参照の働きを示す。'),
    14:(1,'気象庁の札幌2025年1月の観測値など、出典が確認できる公開資料を使った問題解決。AIの出力を元資料で照合する。','札幌の観測値、OECD賃金、公開テキスト、または自身で取得した公開資料から一つ選ぶ。例：寒さ・降水量の基準に該当する日を抽出して図表・説明を作り、基準を変更して結果を更新する。'),
    }
    out=[]
    for i,l in enumerate(lessons,1):
        a=list(l);idx,practice,task=p[i];a[4]=list(a[4]);a[4][idx]=practice;a[5]=task
        if i==2:a[4][1]='日時・対象・制約を明記した指示と曖昧な指示を作り、AIまたは学生同士で出力を比較。'
        if i==4:a[4][1]='原文・自分の訳・外務省仮訳・別の訳を比較。原文の一語が持つ意味を確認する。';a[6]='Word（.docx）。原文・公式仮訳・自分の訳・比較・出典を含める。'
        if i==5:a[4][1]='NASAの記録で写真の撮影日とフレーム番号、合成画像の作成方法を照合し、照合できない主張を区別する。'
        if i==8:a[6]='Excel（.xlsx）＋CSV。気象庁の公開観測値を利用。'
        if i==9:a[6]='Excel表（出典・日付・分類）＋短い説明。求人本文は転載せず、必要項目のみ記録。'
        if i==10:a[4][2]='「NAを0とみなして平均する」という計算方針を、実データの非欠損値だけの計算と比較。';a[4][1]+=' 気温を°Cへ変換する。'
        if i==12:a[4][1]='配布CSVをExcelで開き、並べ替え、フィルタ、ピボットテーブルで部門×性別×合否の人数を集計する。'
        if i==13:a[6]='Excel（原文、分類、人間・AIまたは他者の比較、関数による集計、変更テスト）。'
        a[8]+=' 一次資料・出典欄を確認する。';out.append(tuple(a))
    return out

def rate(a,r):return f'{a}/{a+r} = {100*a/(a+r):.1f}%'
def weather_table(days):
    return table(['日付','平均 °C','最高 °C','最低 °C','降水量 mm'],[[f'1/{i}',*weather[i-1]] for i in days])
def weather_plot():
    vals=[float(r[0]) for r in weather]
    # Hand-coded data plot rendered as HTML; height/positions calculated from observed values.
    return '<div class="weather-plot" role="img" aria-label="2025年1月札幌の日平均気温。最低は17日マイナス4.8度。最高は20日2.6度。"><div class="weather-axis"><span>+4°C</span><span>0°C</span><span>−6°C</span></div><div class="weather-series">'+''.join(f'<div class="weather-day" title="1/{i}: {v}°C"><span class="weather-dot" style="bottom:{(v+6)*10:.1f}%"></span><small>{i if i in [1,5,10,15,20,25,31] else ""}</small></div>' for i,v in enumerate(vals,1))+'</div></div>'
def photo():
    return f'<a href="{h(PHOTO)}"><img class="source-photo" src="{h(LOCAL_PHOTO)}" alt="アポロ17号の宇宙から撮影された地球。アフリカ大陸と雲が見える。" loading="lazy" width="540" height="540"></a><p class="figure-legend">NASA / AS17-148-22727。<a href="{h(LOCAL_PHOTO)}" download>教材内の画像（JPG）を保存</a>。<a href="{h(NASA,quote=True)}">NASAの撮影記録</a>・<a href="{h(PHOTO)}">元の画像</a>。</p>'
def figures_for(i):
    f={
    1:(fig('大学公式通知から確認する3つの日時',table(['項目','通知に示された時点'],notice_rows),'出典：北星学園大学、2026/12/21更新。過去の案内の要約。'),fig('回答を評価するための照合表',table(['確認する事実','どの資料に戻るか'],[['年内発送','発送についての記述'],['年内受付','問い合わせ・申請受付の記述'],['年始再開','再開日時の記述']]),'AI回答は学生が生成する。表は照合手順であってAIが実際に回答した内容ではない。')),
    2:(fig('実際の通知：受付と発送は別の期限',table(['項目','日時'],notice_rows),'出典：北星学園大学。発送期限・受付期限を区別する。'),fig('相手が行動できる案内の構成',table(['問うこと','通知から得られる情報'],[['受付はいつまで？','12/24 17:00まで'],['年内発送の時点','12/22まで（申込期限ではなく、当日の申込みも年内発送とは限らない）'],['次はいつ？','1/6 13:00に受付再開'],['申請するには？','教育支援課へ電話後、案内されたメール宛先へ申請'],['年内発送を保証する申込期限','資料には明記されていない']]),'当時の通知・暫定案内に基づく。詳しい連絡先・条件は配布要約に記載。分からない期限を推測しない。実際の申請はしない。')),
    3:(fig('実在する授業サイトのファイル構成','<pre class="file-tree">joho-nyumon-2027/\n├ README.md\n├ build.py\n├ docs/\n│  ├ index.html\n│  ├ week05.html\n│  ├ assets/\n│  │  ├ style.css\n│  │  └ main.js\n│  └ data/\n│     └ sapporo-weather.csv\n</pre>','実資料版の公開コミットから抜粋。教材の場所と拡張子を確認する。'),fig('同期と共有の違い',table(['操作','公式資料で確認すること'],[['PCとOneDriveの同期','ファイルを複数端末で更新'],['共有リンク','誰が閲覧・編集できるか'],['検索','名前・内容から見つける']]),'Microsoft公式説明に基づく概念の整理。実際の検索時間は各自で測定。')),
    4:(fig('世界人権宣言 第1条 第1文','<blockquote class="source-quote" lang="en">'+h(en)+'</blockquote><blockquote class="source-quote">'+h(ja)+'</blockquote>','英語原文：国連、1948年。日本語：外務省仮訳。'),fig('対訳の対応を調べる',table(['英語','公表された日本語の対応'],[['born free','生れながらにして自由'],['dignity','尊厳'],['rights','権利']]),'公式仮訳も翻訳の一つ。異なる訳で何が保持され、何が変わるか原文から確かめる。')),
    5:(fig('実写真：アポロ17号から見た地球',photo(),'NASA、1972年12月7日。公開画像AS17-148-22727。生成画像ではない。'),fig('観測データを合成した画像との比較',f'<a href="{h(NASA_COMPOSITE)}"><img class="source-photo composite-thumb" src="{h(LOCAL_COMPOSITE)}" width="600" height="600" alt="衛星観測データから合成した2002年の地球像。"></a><p class="figure-legend">NASA Earth Observatory / Blue Marble 2002。陸域・沿岸海域は2001年6〜9月、雲は2日分のMODIS画像を合成。2002年は公開年。<a href="{h(LOCAL_COMPOSITE)}" download>教材内の画像（JPG）を保存</a>。<a href="{h(COMPOSITE_SOURCE_600,quote=True)}">NASAの600px画像</a>。</p>'+table(['主張','根拠'],[['地球の像が写る','表示された画像'],['撮影日 1972/12/7','NASA Scienceの解説'],['2002年公開画像','陸域・沿岸海域の観測は2001年6〜9月、雲は2日分'],['Apollo 17・フレーム22727','NASAの画像ID'],['画像だけで正確な撮影日時を判断','困難。撮影記録が必要']]),'画像の見た目と来歴を分けて記録する。NASAによる教育利用の条件も参照。')),
    6:(fig('2025年の平均年間賃金：4か国',bars([(n,v,'cool' if n=='日本' else 'neutral') for n,v in wages],100000,'ドル','米ドル・購買力平価換算・2025年価格'),'OECD、Full-time equivalent。国を選んだ抜粋。米国は日本の約1.73倍。'),fig('この賃金統計だけでは検証できない因果経路',flow(node('AI利用','導入率・用途を測る'),arrow(),node('生産性','産出・投入を測る'),arrow(),node('賃金','配分・制度も測る')),'因果仮説の模式図。観測点は賃金のみであり、両国の差をAIの効果とは断定できない。')),
    7:(fig('公開写真の来歴と利用条件',table(['観点','確認する資料'],[['写真の制作元','NASAのアーカイブ'],['撮影・識別','1972/12/7、AS17-148-22727'],['再掲載の条件','NASA画像利用ガイドライン'],['個人情報の扱い','個人情報保護委員会FAQ']]),'実際の公開資産を監査する。公開されているだけでは再利用条件は確定しない。'),fig('公開用教材に残すもの',table(['項目','この写真の場合'],[['画像の説明','アポロ17号から撮影した地球'],['出典','NASA、画像ID、URL'],['個人の連絡先','教材に追加しない'],['公開先','授業の目的に必要な範囲']]),'監査記録を残す。利用ガイドラインの確認を省略しない。')),
    8:(fig('札幌の日別観測値（2025年1月）',weather_table([1,2,3,6,7,8]),'気象庁「過去の気象データ検索」の日別値から6日抜粋。配布CSVは31日分。'),fig('1日＝1行、変数＝1列',table(['変数','型・単位・意味'],[['date','日付・観測日'],['mean_C','数値・°C・日平均気温'],['max_C / min_C','数値・°C・日最高／最低'],['precip_mm_original','mm・原表の記号を保存']]),'0.0 は0.5mm未満、-- は降水なし／降水現象による量なし。原資料の説明に従う。')),
    9:(fig('米国のデータ入力職求人：技能記載率',bars([(n,v,'cool' if j==0 else 'neutral') for j,(n,v) in enumerate(skills)],100,'%','全ユニーク求人中の技能言及率'),'O*NET OnLine / Lightcast、2025/7〜2026/6。4技能の抜粋。複数技能言及可。'),fig('指標から何が言えるか',table(['分かること','分からないこと'],[['Excelへの言及率25%','Excelが必須の求人の割合'],['米国の特定職種の傾向','日本の全職種の傾向'],['求人文面での言及','本人の採用確率']]),'求人の記載率と採用確率は別の指標。集計期間が変われば値も変わる。')),
    10:(fig('ニューヨークの大気観測（1973年5月1〜10日）',table(['日','Ozone ppb','Solar.R langley','Wind mph','Temp °F'],[[str(i),*r] for i,r in enumerate(air,1)]),'R datasets::airqualityの最初の10日。NAは欠損。値を創作・補完していない。'),fig('欠損をどう扱うか',table(['計算条件','分母','平均'],[['NAを除外','観測された件数','観測値の合計÷観測件数'],['NAを0と仮定','全行数','仮処理後の合計÷全行数']]),'配布データの件数と平均は自分の式で求める。欠損を0とみなすのは計算上の比較であり観測値ではない。')),
    11:(fig('平均年間賃金の比較（実データ）',bars([('日本',50183,'cool'),('米国',86977,'neutral')],100000,'ドル','OECD 2025年・PPP換算'),'差は36,794ドル。軸の下限を変えても差そのものは変わらない。'),fig('札幌の日平均気温：31日間の観測',weather_plot()+weather_table([17,20,29,30,31]),'2025年1月、気象庁。平均気温と降水量は単位が違う。降水量は積雪深ではない。')),
    12:(fig('1973年 Berkeley大学院入試：合格・不合格人数',table(['部門','男性合格','男性不合格','女性合格','女性不合格'],[[str(x) for x in r] for r in ucb]),'R UCBAdmissionsの実データ。合格率は各群の合格人数÷応募人数。率と全体集計はExcelで自分で算出する。'),fig('部門別と全体の関係を調べる',table(['集計対象','男性合格率','女性合格率'],[['全6部門','（計算）','（計算）'],['A・F合計','（計算）','（計算）'],['A部門を同じ割合にする','（計算）','（計算）']]),'個人の学力、選考基準などを記録していないため、データの集計だけで原因は判断できない。')),
    13:(fig('夏目漱石『吾輩は猫である』冒頭',''.join(f'<p class="source-quote">{h(s)}</p>' for s in sentences[:5]),'青空文庫公開テキスト。ルビを除いた転記。配布CSVには8文を収録。'),fig('テキストを分類するための観測単位',table(['文番号','文字列に「猫」','文字列に「人間」'],[[str(i),str(int('猫' in s)),str(int('人間' in s))] for i,s in enumerate(sentences,1)]),'文字列の有無を機械的に数えた結果。代名詞「吾輩」等による猫への言及は別に人間とAIで判定する。')),
    14:(fig('札幌の観測値で条件を変えて検証する',weather_plot()+weather_table([15,16,17,19,20,30]),'気象庁2025年1月の実データ。条件変更は分析上の操作であり予報ではない。'),fig('条件を変更して結果を比較する',table(['問いの例','元の列','条件変更'],[['日平均気温が基準未満の日数','B列：日平均気温（℃）','基準温度を変える'],['降水量が基準以上の日数','F列：数値化した降水量（mm）','正の基準値を変える']]),'該当日数は自分で数式を使って求める。閾値は学習上の条件であり安全基準ではない。'))
    }
    return f[i]
