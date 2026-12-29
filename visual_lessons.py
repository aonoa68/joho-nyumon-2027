"""Short, visual lesson opening. Figures distinguish real sources from conceptual diagrams."""
from html import escape as h
from figures import fig, flow, node, arrow, grid, table
from real_materials import weather_plot, photo
from pathlib import Path
# Conceptual captions and task route: preserve the evaluated tasks in build.py.
KEY = {
1: ('AIの回答と正しさは別。元の通知で確かめる。','ID・パスワードはAIに渡さない。','比較表と受講確認メールを自分で完成させる。'),
2: ('丁寧な文でも、相手が行動できなければ不十分。','受付期限と発送期限は別。不明な期限は推測しない。','宛先・件名・本文・署名・添付を確認する。'),
3: ('階層で探す方法と名前で探す方法を比べる。','PC内の場所、URL、共有権限は別。','速さと正確さを実測して判断する。'),
4: ('流暢さと意味の正確さは別。','訳語によって伝わる意味が変わる。','原文・公式仮訳・自分の訳を区別する。'),
5: ('自然に見えることは、本物である証拠ではない。','写真と観測データの合成は作成過程が異なる。','画像と撮影・観測記録を一緒に確かめる。'),
6: ('生産性が上がっても賃金が上がるとは限らない。','購買力平価で比較した賃金は手取りではない。','仮説を分け、反証に必要なデータを考える。'),
7: ('公開されていることと再利用できることは別。','出典・利用条件・公開範囲を確認する。','不明な場合は保留。実際に外部公開しない。'),
8: ('1日が1行、変数が1列。','日付・数値・記号の違いを保持する。','0.0と--は別。元のCSVを上書きしない。'),
9: ('求人での技能の言及と、採用確率は別。','必須・歓迎・記載なし・不明を同じ基準で分類。','地域・職種・集計期間の異なるデータを混同しない。'),
10: ('観測されなかった値は0ではない。','平均は合計と分母の両方で決まる。','元データを残し、加工結果と判断を検証する。'),
11: ('同じ値でも縦軸の範囲で印象は変わる。','気温と降水量は単位が違う。','別の軸を使うときは凡例と単位を明示する。'),
12: ('全体の率と部門別の率は異なりうる。','合計人数から率を求め、応募者構成を変えて比較。','観察された差だけでは原因は断定できない。'),
13: ('同じ語がなくても、文脈で同じ対象を指すことがある。','分類ルールを決め、1文ごとに0/1で記録。','割合は件数÷文数。分類の違いを説明する。'),
14: ('問い→データ→分析→結果→検証。','同じ条件で再計算し、条件を1つ変えて比べる。','出典・式・単位・限界を記録する。')
}
ROUTE={
1: ('通知を読む','6列の比較表','元資料と照合','Excel提出＋メール送信'),
2: ('通知を読む','案内の下書き','期限・行動を改善','改善前後＋理由'),
3: ('6ファイルを保存','2通りの整理','3件×2方式を測定','Excel 1冊で提出'),
4: ('原文・仮訳を読む','自分と比較用の訳','3語の意味を比較','Word 1ページ'),
5: ('NASAの2画像','Wordに並べる','来歴を表で比較','Word＋出典'),
6: ('OECD統計','差額・倍率を計算','相反する2仮説','Word 2ページ'),
7: ('NASA資料','公開用下書き','利用条件を監査','Word＋監査表'),
8: ('3日分を転記','CSVを保存・確認','31日分をExcelへ','Excel＋辞書＋CSV'),
9: ('5件の求人資料','2技能を分類','分類件数を集計','Excel＋説明'),
10: ('大気観測10日分','欠損の処理を比較','平均・摂氏を計算','Excel＋監査表'),
11: ('元データとブックを準備','縦棒を2枚作る','複合グラフ用の表を作る','Excel保存＋説明'),
12: ('入試人数データ','ピボットで人数集計','部門別の合格率','Excel＋因果の説明'),
13: ('漱石の原文8文','自分と比較用分類','関数で件数・割合','Excel＋変更テスト'),
14: ('問い・元データを準備','分析対象を選ぶ','条件変更・グラフ更新','Excel・Word提出')
}
# Each task card links to its own material, worked step, official screenshot, or submission check.
# An optional second link exposes a related operation without adding a new prose section.
TARGETS={
1: [('downloads','first-setup','Officeの準備'),('tutorial-step-3','operation-step-2','Excelの画面'),('comparison-answers','tutorial-step-4','比較表の入力'),('mail-format','submission-check','提出前確認')],
2: [('downloads',),('tutorial-step-2','operation-step-1','メール操作'),('tutorial-step-4','task-example','比較用の文'),('tutorial-step-5','operation-step-2','添付の画面')],
3: [('downloads','operation-step-1','フォルダー画面'),('tutorial-step-3','operation-step-2','コピー・命名'),('operation-step-3','tutorial-step-4','検索・計時の詳細'),('task-step-2','finished-example','完成見本','submission-check','提出前確認')],
4: [('downloads',),('tutorial-step-3','task-example','比較用の訳'),('tutorial-step-4','screen-table','表の操作画面'),('tutorial-step-5','submission-check','提出前確認')],
5: [('materials','downloads','来歴の資料'),('tutorial-step-2','screen-picture','画像の操作画面'),('tutorial-step-4','task-example','比較表の形'),('tutorial-step-5','submission-check','提出前確認')],
6: [('downloads',),('tutorial-step-2','task-example','計算の例'),('tutorial-step-4','tutorial-step-3','Wordの構成'),('tutorial-step-5','finished-example','2ページの見本')],
7: [('materials','downloads','画像の記録'),('operation-step-1','tutorial-step-1','Wordの準備'),('tutorial-step-2','operation-step-2','文書検査'),('task-example','submission-check','提出前確認')],
8: [('weather-exercise','downloads','31日分の元データ'),('operation-step-2','tutorial-step-2','CSV確認の詳細'),('operation-step-3','operation-step-4','列の型を指定'),('tutorial-step-4','submission-check','提出前確認')],
9: [('downloads','task-example','求人5件の資料'),('tutorial-step-3','tutorial-step-2','判断の根拠'),('tutorial-step-5','screen-formula','Excelの操作画面'),('submission-check','finished-example','提出見本')],
10: [('downloads',),('tutorial-step-2','tutorial-step-3','加工用の式'),('tutorial-step-4','screen-formula','数式の操作画面'),('task-example','submission-check','提出前確認')],
11: [('tutorial-step-1','downloads','賃金・気象データ'),('operation-step-1','operation-step-2','→ 軸の上下限'),('operation-step-3','operation-step-4','→ 第2軸の複合グラフ','operation-step-5','→ 日付ラベルを調整'),('task-step-3','submission-check','提出前確認')],
12: [('downloads','tutorial-step-1','24行を確認'),('operation-step-1','operation-step-2','→ フィールドを配置','operation-step-3','→ 値を合計に設定'),('tutorial-step-3','tutorial-step-4','→ 全体・A/F合計','tutorial-step-5','→ 50:50と条件変更'),('task-step-3','submission-check','提出前確認')],
13: [('downloads',),('tutorial-step-2','tutorial-step-3','比較用の式'),('tutorial-step-4','screen-formula','数式の操作画面'),('tutorial-step-5','submission-check','提出前確認')],
14: [('tutorial-step-1','downloads','公開データ'),('tutorial-step-2','tutorial-step-3','降水量の式'),('tutorial-step-4','operation-step-1','グラフの操作画面'),('operation-step-2','operation-step-3','→ 2ファイル保存','submission-check','提出前確認')]
}
def route(i):
    rows=[]
    for n,(label,target) in enumerate(zip(ROUTE[i],TARGETS[i]),1):
        main,*extra=target
        if i==14 and n==2:
            rows.append('<li><strong>分析対象を選ぶ</strong><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.35rem"><a class="route-main" style="border:1px solid #cadae0;padding:.4rem;border-radius:4px;text-align:center" href="#tutorial-step-2">気温</a><a class="route-main" style="border:1px solid #cadae0;padding:.4rem;border-radius:4px;text-align:center" href="#tutorial-step-3">降水量</a></div><a class="route-extra" href="#tutorial-step-7">その他のテーマ</a></li>')
            continue
        tail=''.join(f'<a class="route-extra" href="#{extra[j]}">{h(extra[j+1])}</a>' for j in range(0,len(extra),2))
        rows.append(f'<li><a class="route-main" href="#{main}">{h(label)}</a>{tail}</li>')
    return '<ol class="visual-route" aria-label="課題の流れ">'+''.join(rows)+'</ol>'

def keypoints(i):
    return '<ul class="key-points">'+''.join(f'<li>{h(x)}</li>' for x in KEY[i])+'</ul>'

def timeline():
    return '<div class="notice-line"><div><b>12/22</b><span>年内発送の時点</span></div><div><b>12/24 17:00</b><span>年内の受付終了</span></div><div><b>1/6 13:00</b><span>年始の受付再開</span></div></div>'

def concept(i):
    f={
       1: ('照合の考え方', flow(node('公式通知','判断の根拠','cool'),arrow(),node('自分とAIの回答','日時・意味を比較'),arrow(),node('一致／不一致','根拠を記録','warm')), '比較結果ではなく照合の手順。'),
       2: ('受付と発送の関係',timeline(),'北星学園大学 2026年12月21日更新の通知。申込期限は資料からは不明。'),
       3: ('同じファイルを2通りで探す',grid(flow(node('フォルダー'),arrow(),node('サブフォルダー'),arrow(),node('目的のファイル')),flow(node('検索欄'),arrow(),node('ファイル名'),arrow(),node('目的のファイル'))),'模式図。どちらが速いかは自分の測定で判断。'),
       4: ('一つの原文、複数の訳',flow(node('dignity','英語原文','cool'),arrow(),grid(node('尊厳','公式仮訳'),node('人としての尊さ','比較用訳'))),'世界人権宣言第1条の語を例示。意味の違いは自分で説明する。'),
       6: ('同じ生産性向上でも配分が異なる',flow(node('生産性向上','仮説'),arrow(),grid(node('賃金の増加'),node('企業利益の増加'))),'因果仮説の模式図。実際の配分割合を示していない。'),
       7: ('確認する対象：NASAの公開写真',photo(),'1972年12月7日、アポロ17号。出典・利用条件・公開範囲を確認する。'),
       8: ('実測値の分布：日平均気温',weather_plot(),'気象庁、札幌2025年1月。31日分の日平均気温。'),
       9: ('求人文面の分類ルール',flow(node('技能の記載を読む','Excelと生成AIを別々に'),arrow(),grid(node('応募条件で明示','必須／歓迎'),node('職務のみ・範囲不足','不明'),node('応募資格を確認でき、記載なし','記載なし'),cols=1)),'判定の優先順位：応募条件の明示→確認範囲・職務のみ→記載なし。'),
       10: ('欠損値の扱いで分母が変わる',grid(node('観測値のみ','合計 ÷ 数値の件数','cool'),node('NAを0と仮定','合計 ÷ 全行数','warm')),'実測値を置き換えたのではなく、計算上の仮定を比較する。'),
       11: ('グラフの2つの尺度',grid(node('折れ線：日平均気温','左軸 ℃','cool'),node('棒：日降水量','右軸 mm','warm')),'第2軸を使う複合グラフの読み方。実際の観測値は配布資料から描く。'),
       12: ('部門ごとの合格率と構成比',flow(grid(node('A部門','合格率 × 応募割合'),node('F部門','合格率 × 応募割合')),arrow(),node('A・Fの合計率','重み付き平均')),'模式図。各率と割合は1973年の実データから計算する。'),
       13: ('文字の一致と文脈の意味',grid(node('「猫」','文字列の有無を数える'),node('「吾輩」','文脈で誰を指すか考える')),'夏目漱石『吾輩は猫である』の実際の語。各文の分類は課題で行う。'),
       14: ('条件変更の前後を記録',flow(node('同じ元データ','変数と単位を固定'),arrow(),grid(node('条件1','日数を計算'),node('条件2','日数を再計算')),arrow(),node('結果を比較','差・理由・限界')),'閾値は学習用の分析条件。答えは元データを使って求める。'),
    }.get(i)
    return fig(*f) if f else ''

def fold(title, content, klass=''):
    return f'<details class="resource-detail {klass}"><summary>{h(title)}</summary><div class="detail-content">{content}</div></details>'

def previews(i):
    # The previews are rendered from the existing downloadable example files, never assignment answers.
    p=Path('docs/assets/previews')
    images=sorted(p.glob(f'week{i:02}-*.webp'))
    if not images:
        # Keep actual example tables visible even when spreadsheet image rendering is unavailable.
        import json
        data=json.loads(Path('example_content.json').read_text(encoding='utf-8'))[str(i)]
        tables=data.get('tables',[])
        if not tables:return ''
        rows=tables[0]
        return fig('別題材の完成見本：表の抜粋',table([str(x) for x in rows[0]],[[str(x) for x in row] for row in rows[1:5]]),'完成見本の表から掲載。全体は下のファイルで確認。')
    return '<div class="preview-grid">'+''.join(f'<figure><a href="assets/previews/{x.name}" target="_blank" rel="noopener"><img src="assets/previews/{x.name}" alt="第{i}回 完成見本の表示例（{x.stem.split("-")[-1]}）" loading="lazy"></a><figcaption>完成見本の表示例（拡大可）</figcaption></figure>' for x in images)+'</div><p class="muted tiny">別題材の見本ファイルをLibreOfficeで表示したもの。Microsoft Officeの実操作画面ではありません。</p>'
