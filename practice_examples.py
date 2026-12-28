"""Supplemental beginning skills and completed examples; never the assigned dataset."""
from pathlib import Path
from html import escape as h
import json
D=Path('docs')
# Microsoft-hosted, unmodified screenshots from the cited official support articles.
SCREEN={
'folders':('https://support.microsoft.com/en-us/windows/media/file-explorer-known-folders-png.png','https://support.microsoft.com/en-us/windows/experience/fileexplorer/file-explorer-in-windows','Windows 11：エクスプローラーの既知のフォルダー','左の Documents（ドキュメント）、Downloads（ダウンロード）を探す。'),
'context':('https://support.microsoft.com/en-us/windows/media/file-explorer-context-menu-png.png','https://support.microsoft.com/en-us/windows/experience/fileexplorer/file-explorer-in-windows','Windows 11：ファイルの右クリックメニュー','Copy（コピー）、Paste（貼り付け）、Rename（名前の変更）の位置を確認。'),
'extension':('https://support.microsoft.com/ja-jp/windows/media/file-name-extensions-png.png','https://support.microsoft.com/ja-jp/windows/experience/storage-filemanagement/common-file-name-extensions-in-windows','Windows：拡張子の表示設定','表示→表示→ファイル名拡張子をオンにする。'),
'word':('https://support.microsoft.com/ja-jp/word/media/word2016ui.png','https://support.microsoft.com/ja-jp/word/word-for-new-users','Word 2016：文書編集画面（公式例）','上部のタブ・リボンと、本文を入力する白い領域を見分ける。'),
'table':('https://support.microsoft.com/ja-jp/word/media/wd-genericscreen-inserttablegrid.png','https://support.microsoft.com/ja-jp/word/training/insert-a-table','Word：表を挿入するグリッド','必要な列数・行数までマウスを動かしてクリックする。'),
'picture':('https://support.microsoft.com/ja-jp/word/media/picture-location.png','https://support.microsoft.com/ja-jp/word/training/insert-pictures','Word：画像の取得場所を選ぶ画面','自分で保存した画像はこのデバイスから選ぶ。'),
'wrap':('https://support.microsoft.com/ja-jp/word/media/wd-genericscreen-wraptextaroundpicture.png','https://support.microsoft.com/ja-jp/word/training/insert-pictures','Word：画像の文字列の折り返し','行内または四角形を選ぶ。画面例の素材は課題と無関係。'),
'formula':('https://support.microsoft.com/ja-jp/excel/media/xl-015-autosumone.jpg','https://support.microsoft.com/ja-jp/excel/create-a-simple-formula-in-excel','Excel：数式入力と選択範囲','数式バーと、色の付いた参照範囲を見る。'),
'result':('https://support.microsoft.com/ja-jp/excel/media/xl-15autosumresult.jpg','https://support.microsoft.com/ja-jp/excel/create-a-simple-formula-in-excel','Excel：Enterで確定した数式の結果','セルには計算結果、数式バーには式を表示できる。'),
'pivotstart':('https://support.microsoft.com/ja-jp/excel/media/select-pivottable-source.png','https://support.microsoft.com/ja-jp/excel/get-started/create-a-pivottable-to-analyze-worksheet-data','Excel：ピボットテーブルのデータ範囲の指定','範囲と新しいワークシートを確認して決定する。'),
'pivotfields':('https://support.microsoft.com/ja-jp/excel/media/pivot-table-fields-02-300px.png','https://support.microsoft.com/ja-jp/excel/get-started/use-the-field-list-to-arrange-fields-in-a-pivottable','Excel for Windows：ピボットテーブルのフィールド一覧','項目名を下部の行・列・値の各領域へドラッグする。'),
'pivotvalue':('https://support.microsoft.com/ja-jp/excel/media/excel-pivottable-valuefieldsettings2.png','https://support.microsoft.com/ja-jp/excel/get-started/create-a-pivottable-to-analyze-worksheet-data','Excel：値フィールドの設定ダイアログ','人数を集計するなら合計を選択する。個数は行数を数える。'),
'combo':('https://support.microsoft.com/ja-jp/office/media/e71e0726-1cd3-401a-983a-8be362598600.jpg','https://support.microsoft.com/ja-jp/office/excelexp/add-or-remove-a-secondary-axis-in-a-chart-in-excel','Excel：第2軸つき複合グラフの実画面','左と右の軸は別の単位。凡例を見て系列を対応させる。'),
'comboanim':('https://support.microsoft.com/ja-jp/office/media/0c1a14c8-2dd2-4572-9367-5ebfd905970a.gif','https://support.microsoft.com/ja-jp/office/excelexp/add-or-remove-a-secondary-axis-in-a-chart-in-excel','Excel：複合グラフの第2軸の操作例','線と棒を見分け、値のスケールを確認する。')}
from operation_routes import NEW_SCREENS, ROUTES, OFFICIAL
SCREEN.update(NEW_SCREENS)
SC={
1:['folders','extension','word','formula'],2:['word','folders'],3:['folders','context','extension'],
4:['word','table'],5:['picture','wrap','table'],6:['word','table'],7:['picture','word'],
8:['folders','formula','result'],9:['formula','result'],10:['formula','result'],11:['combo','comboanim','formula'],
12:['pivotstart','pivotfields','pivotvalue'],13:['formula','result'],14:['formula','combo','word']}
EXTRA={
1:[('まずファイルを保存する','Windowsキー＋Eでエクスプローラーを開く。左のダウンロードを開き、今回のファイル名を確認。ドキュメントを開き、Ctrl＋Shift＋Nで新規フォルダーを作り「情報入門01」と入力。Enter。ダウンロードへ戻り、対象1件をクリック、Ctrl＋C、作成したフォルダーを開きCtrl＋V。'),
('Excelを初めて使う','Windowsキーを押し「Excel」と入力、アプリを起動（未インストールなら大学の案内へ）。Ctrl＋O→参照→情報入門01フォルダーからCSVを選ぶ。A列・1行目の交点がA1。1回クリックして入力しEnterで確定する。入力前の半角切替は日本語IMEの半角/全角キー。Ctrl＋Zで元に戻せる。CSVが1列になる場合は第8回の取り込み手順。'),
('名前をつけて保存','F12（またはファイル→名前を付けて保存／コピーを保存）→参照→情報入門01を選ぶ→ファイル名「01_比較」→種類Excelブック（.xlsx）→保存。エクスプローラーから再度開く。指定の大学アカウント入口・Moodleは学内案内を確認し、自分のIDを公開しない。'),
('比較の3項目を揃える','AIなしの場合も、下にある3項目の比較回答を使う。比較例の正誤を通知と照合し、根拠を各行に書く。メールの下書きは件名・宛名・第1回を受講し課題に取り組んだことを伝える一文・署名を記録する。宛先欄は教員が指定しない限り空欄でよい。実際の送付は不要。')],
2:[('下書きの操作','Outlookで新規メール→宛先は空欄（担当者指定の場合のみ入力）。Cc/Bccは宛先欄の右側またはオプション。添付クリップ→このコンピューターから参照→先に作った練習ファイルを選択。保存または閉じて下書きに残し、実際には送信しない。Wordに改善前・後、変更理由、添付したファイル名、Cc/Bccを使う場合の理由を書けば確認可能。')],
3:[('フォルダー構造を先に作る','ドキュメント→情報入門03→階層と名前検索を作成。階層内に資料・データ。Ctrl＋クリックで複数を選べるが、不慣れなら1ファイルずつ実施する。ダウンロードからコピーし、階層と名前検索へ配置。元ファイルは消さない。ファイル名の末尾を表示し、誤って拡張子を変更しない。'),
('検索と計時','階層フォルダーを開いた状態で時計のストップウォッチを開始、目的ファイルの場所を見つけて開いたら停止。名前検索は名前検索フォルダーを開き、右上の検索欄にファイル名を入れる。検索結果の名前・内容を確認して停止。同じ3ファイルを各方式で1回ずつ、計6回。順序、誤り、検索が終わるまで待ったかを書く。時間は各自が測る。OneDrive同期表示と共有権限は別。公開URLはローカルパスと異なる。')],
4:[('訳語を比較する','英語が苦手なら公式仮訳を手掛かりに語を分割。dignity＝尊厳、rights＝権利、free＝自由（文脈で変化）。自分の訳を先に書く。太字は語句をドラッグして選択→ホーム→B。見出しは行にカーソルを置いてホーム→スタイル→見出し1。印刷プレビューで1ページ、収まらなければ段落間隔と不要改行を直す。')],
5:[('写真ファイルを保存する','各図の下の「教材内の画像（JPG）を保存」を押してダウンロードする。NASAの原ページが開けないときも利用できる。形式はJPGのまま。Wordの挿入→画像→このデバイス→ファイル選択。四隅をドラッグする。'),
('観察から記録へ','各画像の下にキャプションと出典。挿入→表で列を「項目・写真・合成画像・判断根拠」の4列、行は見出し＋観察・撮影・作成方法・不明の5行。足りなければ最後のセルでTab。')],
6:[('差・倍率・反証','電卓はWindowsキー→電卓。差は比較対象−基準、倍率は比較対象÷基準。仮説は「もしXならY、Zならこの説明を見直す」と書く。2ページ目の直前でCtrl＋Enter、挿入→ページ番号→下部を選択。横断面統計だけで因果を証明しない。')],
7:[('公開前に別名で保存','下書きの保存先を自分のみアクセスできるフォルダーと仮定。公開はしない。Windows版Wordのファイル→情報→問題のチェック→ドキュメント検査でコメント、文書プロパティ等。Mac/Webで項目がなければファイルのプロパティ・共有設定の確認に切り替え、未確認を監査表で保留とする。監査表は同じWord文書の末尾に置く。')],
8:[('データを取り込む','フォームはこのページの配布CSVを使う（気象庁の原ページは出典確認用）。1日分を追加・照合し、フォームが空欄に戻ったら別の日を入力。不一致・範囲外・重複は追加されないので元表で確認して再入力。3日分が揃うとCSV保存が可能。3日分CSVはメモ帳で開いて照合する。Excelで直接開くと0.0が0に表示されることがあるので、Excelで上書き保存しない。ブラウザ内に記録が残るため、共用PCでは保存後に全消去。Excelのデータ→テキスト/CSVから→ファイル選択→文字コードUTF-8、区切り記号コンマ→読み込み。型を勝手に変換された場合はテキスト指定または変換画面の列型を変更。B〜Dを数値、Eは原表の文字列と記号を保持する。')],
9:[('分類優先ルール','技能ごとに判定する。①応募条件に明示：必須／歓迎。②職務・応募様式だけに登場、包括的なOfficeのみ、または確認範囲が別資料に依存していて要件全体がわからない：不明。③応募資格の欄が配布要約に明示され、詳細を別資料に委ねず、対象技能に言及がない：記載なし。②を③より優先する。AI分類列はAIが行う判定ではなく生成AI技能の要件を指す。'),
('根拠を分ける','根拠欄は「Excelの根拠」「生成AIの根拠」に分けるか、同じセル内で明示。4分類を縦に書き、横に2技能の件数。各列合計が求人件数になることを確認。')],
10:[('セル入力とコピー','F1に見出し、F2を1回クリックして半角で式を入力する。Enterで結果を確定。セル右下の小さな四角（フィルハンドル）を最終行までドラッグする。式の確認はセルを選び数式バーを見る。監査記録は右下の＋から別シートに作り、項目・観察・判断・根拠を列にする。')],
11:[('同じデータからグラフ2枚','対象A1:B3を選ぶ（A1を押したままB3へドラッグ）→挿入→縦棒→集合縦棒。グラフ枠をクリックしてCtrl＋C、空きセル選択→Ctrl＋V。2枚目の縦軸の数字を右クリック→軸の書式設定→軸のオプション→境界値。上下限を指定し、切断とわかるタイトルにする。'),
('複合グラフを作る','H1:J32のように3列を隣接させ、列見出しを含めて選択。コピー時はホーム→貼り付けの▼→値（123）。H列の日付は値貼り付けの後に表示形式を日付へ設定する。日付が系列になる場合はデータの選択で日付を系列から削除し、横軸ラベルをH2:H32に指定する。挿入→組み合わせグラフ→ユーザー設定。気温=折れ線、降水量=集合縦棒。降水量の第2軸ボックスにチェック。左右の℃・mmと凡例を必ず確認。日付ラベルが折れ線と重なる場合は、日付の横軸の書式設定→ラベル→ラベルの位置を「下端／左端」（版によって「低」）に設定する。操作画面と違う時は公式説明のWindowsタブを参照。')],
12:[('フィールドの配置','CSVのA1:D25を選び挿入→ピボットテーブル→新規ワークシート。右側にフィールド名が表示されなければピボットテーブルの中をクリック。departmentを行、genderを列、outcomeを列のgenderの下、countを値へドラッグ。値の項目横の▼→値フィールドの設定→合計→OK。総計を見て24行の個数ではなく人数になったか確認。'),
('計算表のエラーを避ける','A1:G1に見出し、A2:A7に部門。ピボットの列順を必ず読んで人数を転記し、F/Gは元の率を打ち直さず数式を入れる。F2:G2からF7:G7にコピー、8・9行は人数を合計してから率を計算。J1=共通A部門割合、J2=0.5、K1=男性率、L1=女性率、K2/L2に指定式。J2を変える前後を別表に記録。')],
13:[('分類のルールを明文化','省略された主語や代名詞を文脈から含めるか、文字が現れる場合だけとするかを事前に記録。意味が保留でも0/1の暫定値を入れ、I列に理由を書く。機械的文字列判定の分類とは混同しない。'),
('集計の位置','K1=文数、K2=COUNTAの式。L1=件数、M1=比率。N列に「自分 猫・人間・場所」「比較 猫・人間・場所」6行のラベル。L2:L7はC〜HのCOUNTIF、M2:M7は件数÷$K$2。Ctrl＋Zまたは元の値を再入力して変更テストを戻す。')],
14:[('迷ったら条件比較を選ぶ','問い＝「今回のデータで指定した条件に該当する日数はいくつか」。原データシートと分析シートを作成。同じ変数で閾値を2種類選び、結果と差分、式を記録。降水量は原表E列を数値化したF列で集計する。分析のC列は条件文字列、D列は該当日数とし、C1:D3からグラフを作る。グラフをクリック→Ctrl＋C→WordでCtrl＋V。グラフの下にデータ名・期間・単位。WordとExcelを両方開き直し、保存先を確認。')]
}
def screens(keys):
    figures=[]
    for k in keys:
        img,url,title,look=SCREEN[k]
        figures.append(f'<figure class="screen-card"><a href="{h(url)}" target="_blank" rel="noopener"><img src="{h(img)}" alt="{h(title)}" loading="lazy" referrerpolicy="no-referrer"></a><figcaption><strong>{h(title)}</strong><p>{h(look)}</p><a href="{h(url)}" target="_blank" rel="noopener">Microsoft公式の操作説明・画面（外部）</a></figcaption></figure>')
    return '<div class="screen-grid">'+''.join(figures)+'</div>'
def operation_route(i):
    if i not in ROUTES:
        return screens(SC[i])
    rows=[]
    for title,action,check,keys in ROUTES[i]:
        rows.append(f'<li><h4>{h(title)}</h4><p>{h(action)}</p><p class="route-check"><strong>ここまでの確認：</strong>{h(check)}</p>'+ (screens(keys) if keys else '')+'</li>')
    links=''.join(f'<li><a href="{h(url)}" target="_blank" rel="noopener">{h(label)}（Microsoft公式）</a></li>' for label,url in OFFICIAL.get(i,[]))
    return '<section class="route-guide" id="operation-route"><h3>操作の道順と確認</h3><ol class="route-list">'+''.join(rows)+'</ol>'+('<ul class="resource-list">'+links+'</ul>' if links else '')+'</section>'
def beginner(i):
    steps=''.join(f'<li><strong>{h(a)}</strong><p>{h(b)}</p></li>' for a,b in EXTRA[i])
    note='<p class="muted">画面はMicrosoft公式サポートに掲載された実際の操作画像を、改変せず参照表示しています。撮影した学内端末ではありません。版・言語・リボン設定で異なる場合は説明文と公式ページを確認してください。© Microsoft。画像が表示されない場合は画像下の出典リンクを開いてください。</p>'
    extra=''
    if i==1: extra='<div class="practice-example"><h3>AIなしで比較するための回答（照合対象、正答ではない）</h3><ul><li>年内発送は12月22日まで。</li><li>年内受付は12月24日終日まで。</li><li>年始受付は1月6日の午前中から。</li></ul><p>必ず通知の3項目を読み、どの回答が合っているか理由を表に書く。第1回の課題の答えではなく、比較対象の文です。</p></div>'
    if i==2: extra='<p><a href="https://support.microsoft.com/ja-jp/outlook">Outlookの公式サポート</a>：利用している版を選び、新規メールと添付の項目を見る。</p>'
    if i==6: extra='<p><a href="https://support.microsoft.com/ja-jp/word/training/insert-page-numbers">ページ番号の公式手順</a>（Windowsタブ）</p>'
    if i==8: extra='<p><a href="https://support.microsoft.com/ja-jp/excel/get-started/import-or-export-text-txt-or-csv-files">CSVからの取り込みの公式手順</a></p>'
    if i==11: extra='<p><a href="https://support.microsoft.com/ja-jp/office/change-the-scale-of-the-vertical-value-axis-in-a-chart">縦軸の設定</a> / <a href="https://support.microsoft.com/ja-jp/excel/get-started/create-a-chart-from-start-to-finish">グラフ作成の公式手順</a>（Windowsタブ）</p>'
    return '<section id="beginner"><h2>画面で確認する基本操作</h2><ol class="tutorial-steps">'+steps+'</ol>'+note+operation_route(i)+extra+'</section>'
def table(rows):
    return '<div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+h(str(c))+'</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+h(str(c))+'</td>' for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>'
def completed(i):
    sample=json.loads(Path('example_content.json').read_text(encoding='utf-8'))[str(i)]
    files=''.join(f'<li><a download href="examples/{h(f)}">{h(label)} <span class="file-type">{h(f.split(".")[-1].upper())}</span></a></li>' for label,f in sample['files'])
    src=''.join(f'<li><a href="{h(url)}">{h(label)}</a></li>' for label,url in sample['sources'])
    body=''.join('<h3>'+h(x[0])+'</h3><p>'+h(x[1])+'</p>' for x in sample['sections'])
    if i==14: body+='<p>見本のExcelでは数値の閾値列を横軸に明示指定しています。自分の課題では上記のC・D列を作る方法なら、Excelの自動判定で閾値が別系列になるのを防げます。</p>'
    tabs=''.join(table(x) for x in sample.get('tables',[]))
    return f'<section id="finished-example" class="finished-example"><h2>完成見本（本課題とは別の題材）</h2><p class="sample-warning">提出形式と操作を確認するための見本です。本課題の答えではありません。見本をそのまま提出せず、上の配布資料で自分の課題を作ってください。</p><h3>{h(sample["title"])}</h3>{body}{tabs}<h3>完成ファイル・別データ</h3><ul class="resource-list">{files}</ul><p>見本のWord・Excelファイルは編集可能です。授業用端末で直接作成・撮影した画面ではなく、内容・形式を再現した文書です。</p><h3>見本の出典</h3><ul class="resource-list">{src}</ul></section>'
