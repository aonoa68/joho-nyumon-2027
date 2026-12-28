"""Accessible, self-contained HTML teaching figures for the 2027 course."""
from html import escape as h
import math

def node(title, note='', tone=''):
    return f'<div class="diagram-node {tone}"><strong>{h(title)}</strong>{f"<span>{h(note)}</span>" if note else ""}</div>'

def arrow(label='', down=False):
    return f'<div class="diagram-arrow"><span aria-hidden="true">{"↓" if down else "→"}</span>{f"<small>{h(label)}</small>" if label else ""}</div>'

def flow(*nodes):
    return '<div class="diagram-flow">'+''.join(nodes)+'</div>'

def grid(*nodes, cols=2):
    return f'<div class="diagram-grid" style="--cols:{cols}">'+''.join(nodes)+'</div>'

def fig(title, content, caption):
    return f'<figure class="lesson-figure"><h3>{h(title)}</h3>{content}<figcaption>{h(caption)}</figcaption></figure>'

def table(headers, rows, emphasize=()):
    return '<div class="figure-table-wrap"><table class="figure-table"><thead><tr>'+''.join(f'<th scope="col">{h(x)}</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td{" class=emph" if (i,j) in emphasize else ""}>{h(x)}</td>' for j,x in enumerate(row))+'</tr>' for i,row in enumerate(rows))+'</tbody></table></div>'

def split(title1, note1, title2, note2, connector='≠'):
    return '<div class="diagram-compare">'+node(title1,note1,'cool')+f'<span class="diagram-symbol" aria-hidden="true">{h(connector)}</span>'+node(title2,note2,'warm')+'</div>'

def bars(rows, maxval=100, unit='%', legend=''):
    return '<div class="figure-bars">'+(f'<p class="figure-legend">{h(legend)}</p>' if legend else '')+''.join(f'<div class="figure-bar-row"><span>{h(label)}</span><div class="figure-track"><div class="figure-fill {tone}" style="width:{value/maxval*100:.2f}%"></div></div><b>{value}{h(unit)}</b></div>' for label,value,tone in rows)+f'<div class="figure-scale"><span>0</span><span>{maxval}{h(unit)}</span></div></div>'

def allocation(label, wage, profit):
    return f'<div class="allocation"><strong>{h(label)}（賃金 {wage}・利益 {profit}）</strong><div class="allocation-bar"><span class="alloc-wages" style="flex:{wage}">{wage}</span><span class="alloc-profit" style="flex:{profit}">{profit}</span></div></div>'

def branch(top, left, right):
    return '<div class="diagram-branch">'+top+'<div class="branch-connector" aria-hidden="true"></div>'+grid(left,right)+'</div>'

def doc(title, items, tone=''):
    return f'<div class="figure-document {tone}"><div class="doc-title">{h(title)}</div>'+''.join(f'<div class="doc-line"><b>{h(k)}</b><span>{h(v)}</span></div>' for k,v in items)+'</div>'

def example(text):
    return f'<div class="diagram-note">{h(text)}</div>'

def matrix():
    rows = [
        ('自分で説明できる','簡素だが理解あり','高品質・理解あり'),
        ('説明できない','未完成・理解不明','高品質でも理解不明'),
    ]
    return table(['本人の理解＼提出物','完成度：低','完成度：高'], rows, [(1,2)])

def plot(title, x_label, y_label, kind, values):
    # Small schematic plots: the coordinate system, not a decorative icon, conveys the relationship.
    series=''
    if kind in ('bar','hist'):
        n=len(values)
        for i,v in enumerate(values):
            x=100*(i+.5)/n; w=100/n*(.96 if kind=='hist' else .56)
            series+=f'<span class="mini-bar" style="left:{x-w/2:.2f}%;width:{w:.2f}%;height:{v}%"></span>'
    else:
        if kind=='line':
            for (x,y),(x2,y2) in zip(values,values[1:]):
                series+=f'<span class="mini-segment" style="left:{x}%;bottom:{y}%;--dx:{x2-x};--dy:{y2-y}"></span>'
        for x,y in values:
            series+=f'<span class="mini-point" style="left:{x}%;bottom:{y}%"></span>'
    return f'<div class="plot-sample"><strong>{h(title)}</strong><div class="mini-chart"><div class="mini-y">{h(y_label)}</div><div class="mini-axes">{series}</div><div class="mini-x">{h(x_label)}</div></div></div>'

def slopeplot():
    pairs=[('簡単な案件',90,80),('難しい案件',50,40),('全体',55.7,76.4)]
    blocks=[]
    for name,a,b in pairs:
        tone='reverse' if b>a else ''
        blocks.append(f'<div class="slope-row {tone}"><strong>{h(name)}</strong><div class="slope-pair"><span class="slope-a" style="--value:{a}%">A {a:g}%</span><span class="slope-b" style="--value:{b}%">B {b:g}%</span></div></div>')
    return '<div class="slope-chart"><div class="slope-ticks"><span>0%</span><span>25%</span><span>50%</span><span>75%</span><span>100%</span></div>'+''.join(blocks)+'</div>'

def evidence_trace():
    # Same reported event, differing evidence; no fabricated photograph is presented as a source.
    return '<div class="evidence-sheet">'+doc('資料A｜記録が残っている',[('主張','ある日の現場の画像'),('一次資料','元ファイル、撮影者、撮影日時'),('確認','別資料と照合可能')])+doc('資料B｜出所が分からない',[('主張','同じ現場の画像'),('一次資料','なし。転載された画像のみ'),('確認','作成・編集の経緯は不明')])+'</div>'

def word_occurrence():
    return '<div class="word-example"><p class="sample-review">「<mark>値段</mark>は安いが、<mark>接客</mark>は遅い」</p><div class="word-to-data"><span>価格</span><b>1</b><span>接客</span><b>1</b><span>品質</span><b>0</b></div><p class="figure-legend">複数分類を許すルールの例：一つのレビューから複数の項目を記録する。</p></div>'

FIGURES={
1: (
 fig('成果物と理解は別のもの',matrix(), 'AIで成果物が良くなっても、本人が内容を説明し修正できるとは限らない。'),
 fig('同じ案内文から二つの回答を比較',grid(doc('回答A', [('集合','10:00'),('持ち物','学生証')],'cool'),doc('回答B',[('集合','11:00'),('持ち物','学生証')],'warm'))+example('元の架空案内：集合10:00、持ち物は学生証。'), '答えの流暢さではなく、元文の記述と照合して判断する。架空の例。')),
2: (
 fig('コミュニケーションは相手の行動まで含む',flow(node('送り手','目的・制約'),arrow(),node('メール','宛先・日時・行動','cool'),arrow(),node('受け手','理解して行動','warm')), '丁寧な言葉は手段の一つ。必要な情報がなければ行動にはつながらない。'),
 fig('文面の丁寧さと情報量を比べる',grid(doc('曖昧な案内',[('件名','変更のお知らせ'),('本文','お手数ですが、明日は変更です。')],'warm'),doc('行動できる案内',[('件名','明日の授業：教室変更'),('本文','10:00、A教室からB教室へ。時間は変更なし。')],'cool')), 'どちらも架空の文面。相手が「いつ・どこで・何をするか」を特定できるか確認する。')),
3: (
 fig('階層でたどる／キーワードで探す',grid('<div class="folder-map"><b>授業資料</b><div class="folder-level">├ 情報入門<div class="folder-level">├ 2027<br>└ 2026</div>└ 統計学</div></div>',node('検索：情報入門 2027','結果：情報入門_2027_課題.xlsx、情報入門_2027_案内.pdf','cool')), '階層は保存場所をたどる方法、検索は名前や内容を手がかりに探す方法。両方を組み合わせられる。'),
 fig('同期されることと、他人が閲覧できることは別',flow(node('自分のPC','編集したファイル'),arrow('同期'),node('クラウド','OneDriveなど','cool'))+branch(node('共有設定','アクセス権を決める'),node('自分だけ','他人は閲覧不可','cool'),node('許可した相手','設定に従って閲覧可','warm')), '同期はデータの更新、共有はアクセスの許可。同期しただけで全員に公開されるわけではない。')),
4: (
 fig('リアルタイム音声翻訳の処理',flow(node('音声','話者の発話'),arrow(),node('音声認識','文字列へ','cool'),arrow(),node('機械翻訳','別の言語へ','cool'),arrow(),node('音声生成','翻訳音声へ','warm')), '典型的な処理を概念的に分けた図。実際のシステムには音声から音声へ直接変換する方式もある。'),
 fig('同じ日本語でも、文脈で意味が分かれる',branch(node('「大丈夫です」','表現は同じ'),node('手助けは必要ですか？','No, thank you.（断る）','cool'),node('けがはありませんか？',"I'm fine.（無事を伝える）",'warm')), '翻訳例は架空の会話。文脈に基づき、何を伝えようとしているかを確認する。')),
5: (
 fig('見た目と来歴は別々に評価する',evidence_trace(), '模式例。画像の見た目だけでなく、撮影・作成の経緯を確認する。来歴が把握できても画像の説明が正しいかは別に確認する。'),
 fig('画像を証拠として使う前に確認する',flow(node('画像を発見','主張との関係は？'),arrow(),node('一次資料を探す','撮影者・公開元・日時'),arrow(),node('照合','他資料・元画像・文脈','cool'),arrow(),node('判断','確認済み／保留／誤り','warm')), '見た目だけで真偽を断定せず、根拠と残る不確実性を記録する。')),
6: (
 fig('AI導入から賃金までには複数の経路がある',flow(node('AI導入','業務の変化'),arrow(),node('生産性','投入に対する産出','cool'))+branch(node('生まれた付加価値','配分の仕組み・需要・交渉など'),node('労働者側','賃金・労働時間・雇用','cool'),node('企業側','利益・再投資など','warm')), '矢印は検討すべき仮説。AIを導入しただけで生産性や賃金が上昇することを意味しない。'),
 fig('同じ生産性の増分でも配分で変わる',allocation('架空の企業A：増分100',70,30)+allocation('架空の企業B：増分100',10,90), '増分を賃金と利益だけに配分すると仮定した説明用の数値。実際の配分や日本の賃金を示すものではない。')),
7: (
 fig('公開された記録はコピーが残る可能性がある',branch(node('公開した文書','元の投稿'),node('自分で削除','元投稿は非表示にできる場合','cool'),node('第三者が複製','転送・保存・引用されたコピー','warm'))+example('元の投稿を消しても、複製まで消せるとは限らない。'), '残り方や削除可能性はサービス・設定・規則によって異なる。'),
 fig('公開前の文書監査',grid(doc('公開前（架空）',[('担当者','氏名と私用連絡先'),('画像','出典不明'),('案内','大学祭の日時')],'warm'),doc('公開用（架空）',[('連絡先','公開用窓口に変更'),('画像','許諾を確認／差替え'),('案内','大学祭の日時')],'cool')), '必要な情報を残し、不要な個人情報や利用条件が不明な素材は公開前に確認・修正する。')),
8: (
 fig('経験をデータにするとき、何を選んでいるか',flow(node('経験','本を読んで面白かった'),arrow('観測'),node('項目を設定','書名・ページ数・分類','cool'),arrow(),node('データ','1行＝1件の読書記録','cool'))+example('表に入らないもの：面白かった理由・読んだ場面・気分など。'), '構造化は比較・集計を可能にする一方、設定しなかった情報を失うことがある。'),
 fig('1行と1列の意味を固定する',table(['書名（文字）','ページ数（数値）','分類（カテゴリ）'],[['架空の本A','20','小説'],['架空の本B','35','研究'],['架空の本C','12','その他']],[(1,1)])+example('行＝読書記録1件、列＝変数、セル＝その記録で観測された値。'), 'フォームの入力、CSV、Excelの表は同じ構造を別の形で表せる。')),
9: (
 fig('観測できる指標と、本当に知りたい対象',split('求人票での記載','Excelが必須／歓迎など','就職できる確率','応募・採用・本人の条件も必要'), '求人票に書かれた技能は観測指標。就職確率を直接測定したものではない。'),
 fig('架空の求人5件の内訳',bars([('必須',2,'cool'),('歓迎',1,'warm'),('記載なし',2,'neutral'),('不明',0,'neutral')],5,'件','Excel技能の記載・配布CSV jobs.csv の集計'), '配布した5件だけの結果。記載なしは「不要」と同義ではない。実際の求人市場には一般化できない。')),
10: (
 fig('AIの回答を検証するための経路',flow(node('元データ','変更前ファイル'),arrow(),node('AIの回答','計算・推測'),arrow(),node('独立した確認','原資料・再計算・単位','cool'),arrow(),node('判断','修正・採用・保留','warm')), '別のAIが同じ回答をしても、同じ誤りを共有している可能性がある。元データに戻れる経路を確保する。'),
 fig('配布CSVの監査：値と判断を分ける',table(['元の記録','意味','扱い方'],[['空欄（分）','未観測の可能性','理由を確認'],['0 分','観測値ゼロ','欠損とは別'],['1 時間','単位が異なる','60分へ変換'],['4500 分','極端な値','根拠がなければ保留']],[(0,2),(3,2)]), '実際の監査では、同じIDが複数ある理由も確認する。元ファイルは保持し、加工用ファイルを分ける。')),
11: (
 fig('同じ80と90でも軸の原点で見え方が変わる',grid('<div class="axis-demo"><strong>軸：0〜100</strong><div class="axis-columns"><div><b>80</b><span style="height:80%"></span><small>A</small></div><div><b>90</b><span style="height:90%"></span><small>B</small></div></div><span class="axis-base">基準 0</span></div>','<div class="axis-demo"><strong>軸：75〜100</strong><div class="axis-columns"><div><b>80</b><span style="height:20%"></span><small>A</small></div><div><b>90</b><span style="height:60%"></span><small>B</small></div></div><span class="axis-base">基準 75</span></div>'), 'どちらもA=80、B=90。差は10で変わらない。棒の長さを比較するグラフは原則としてゼロを起点にする。'),
 fig('知りたいことによって図を選ぶ',grid(plot('棒グラフ','カテゴリ','量','bar',[38,70,53,85]),plot('折れ線グラフ','時間','量','line',[(4,25),(27,48),(49,39),(72,68),(96,82)]),plot('ヒストグラム','値','度数','hist',[18,44,82,62,23]),plot('散布図','変数X','変数Y','scatter',[(12,20),(23,38),(30,24),(45,55),(49,40),(60,67),(72,58),(81,82),(91,70)])), '同じ数値でも目的が異なれば、適切な可視化は変わる。')),
12: (
 fig('グループ別ではAが高いのに、全体で逆転する',slopeplot()+table(['案件','サービスA','サービスB'],[['簡単','9/10 = 90%','80/100 = 80%'],['難しい','30/60 = 50%','4/10 = 40%'],['全体','39/70 ≈ 55.7%','84/110 ≈ 76.4%']],[(0,1),(1,1),(2,2)]), '配布の架空データ simpson.csv を集計。比率の分母が異なるため、単純平均ではなく件数で重み付けする。'),
 fig('AとBでは扱う案件の構成が違う', '<div class="allocation"><strong>A：簡単10件＋難しい60件</strong><div class="allocation-bar"><span class="alloc-wages" style="flex:10">10</span><span class="alloc-profit" style="flex:60">60</span></div></div><div class="allocation"><strong>B：簡単100件＋難しい10件</strong><div class="allocation-bar"><span class="alloc-wages" style="flex:100">100</span><span class="alloc-profit" style="flex:10">10</span></div></div><div class="diagram-key"><span><i class="alloc-wages"></i>簡単</span><span><i class="alloc-profit"></i>難しい</span></div>', '各棒はサービス内の構成比（100%）。Bは簡単な案件が多いため、全体の成功率が高くなる。因果的な優劣までは確定しない。')),
13: (
 fig('言語を数えるには、まず表現を変換する',word_occurrence()+example('否定・皮肉・複数の話題など、元の意味が単純なラベルでは失われることがある。'), '分類基準を定め、複数ラベルを許すか決めるだけでも結果は変わる。'),
 fig('人間とAIが異なる分類をした例',table(['架空レビュー','人間','AIの例'],[['値段は安い','価格','価格'],['店員の説明が丁寧','接客','接客'],['安くて対応も速い','価格','接客']],[(2,1),(2,2)])+example('件数を比べる前に、1レビュー1ラベルか複数ラベルか判断基準を揃える。'), '不一致はどちらかが必ず誤りという意味ではない。なぜ違ったかを原文とルールで確認する。')),
14: (
 fig('人間とAIの協働を、検証のループにする',flow(node('人間','目的・条件を決める'),arrow(),node('AI・道具','案・計算・作業を支援','cool'),arrow(),node('人間','出力を検証・判断','warm'))+example('条件に合わなければ、目的・指示・データを見直してもう一度試す。'), '完成品を得るだけでなく、条件を変えたときに自分で対応できることが到達目標。'),
 fig('最終課題で示す3つの力',grid(node('基礎実技｜6点','自分でファイル・表・図を操作','cool'),node('問題解決｜6点','資料とAIを使い目的に合う成果物を作る','cool'),node('条件変更｜3点','新しい条件で再計算・修正し根拠を示す','warm'),cols=3), '15点の最終課題では、成果物の完成度だけでなく実行・検証・変更を確認する。')),
}

def figures_for(week):
    return FIGURES[week]
