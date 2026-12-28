from pathlib import Path
from html import escape as h
from lessons import lessons
from figures import figures_for
import json
D=Path('docs')
OLD='https://aonoa68.github.io/joho-nyumon/'
parts=[('I','情報技術と人間',1,3),('II','AIと社会の変容',4,7),('III','データによる世界の理解',8,12),('IV','人間とAIの協働',13,14)]
def filename(i):return f'week{i:02}.html'
def score(i):
    if i==14:return (0,0,0,15)
    return (2 if i<=10 else 3 if i<=12 else 4,3 if i<=12 else 4,3 if i in [5,10,11,12,13] else 0,0)
def nav(current):
    out='<a class="home-link" href="index.html">授業トップ</a><a href="guide.html" class="'+('active' if current=='guide' else '')+'">授業の進め方・評価</a><a href="assignments.html" class="'+('active' if current=='assignments' else '')+'">課題一覧</a>'
    for p,t,a,b in parts:
        out+=f'<div class="nav-group">{h(t)}</div>'
        for i in range(a,b+1):
            out+=f'<a class="nav-week {"active" if current==i else ""}" href="{filename(i)}"><span>{i:02}</span>{h(lessons[i-1][0])}</a>'
    return out+f'<a class="archive" href="{OLD}">2026年度版（アーカイブ）</a>'
def shell(title,current,body):
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="北星学園大学 情報入門 2027年度 授業資料・演習・課題"><title>{h(title)}｜情報入門 2027</title><link rel="stylesheet" href="assets/style.css?v=2027-figures-1"><script defer src="assets/main.js"></script></head><body><a class="skip" href="#main">本文へ移動</a><header class="topbar"><button id="menu" aria-expanded="false" aria-controls="sidebar">☰ メニュー</button><a class="brand" href="index.html"><span class="mark">情</span><span>情報入門 <small>2027年度</small></span></a><a class="old-link" href="{OLD}">2026年度版</a></header><div class="layout"><aside id="sidebar" class="sidebar" aria-label="授業ナビゲーション"><div class="sidebar-inner"><label for="search">授業を検索</label><input id="search" placeholder="例：AI・Excel・倫理" type="search"><div id="nav-items">{nav(current)}</div><p class="muted tiny">北星学園大学<br>担当：小野原 彩香</p></div></aside><main id="main">{body}<footer>北星学園大学 情報入門 · 2027年度案<br><span>2026年度教材を基に再設計。正式な授業日程・提出期限・指定教材はMoodleで確認してください。</span></footer></main></div></body></html>'''
def ul(items):return '<ul>'+''.join(f'<li>{h(x)}</li>' for x in items)+'</ul>'
def links(refs):return '<ul class="resource-list">'+''.join(f'<li><a href="{OLD+url}">{h(name)}</a></li>' for name,url in refs)+'</ul>'
downloads={1:[("架空の案内文","notice.txt")],3:[("ファイル整理練習リスト","file-exercise.txt")],7:[("模擬公開文書","doc-audit.txt")],9:[("架空求人サンプル","jobs.csv")],10:[("誤りを含む架空データ","audit.csv")],11:[("架空の気象データ","weather.csv")],12:[("シンプソン練習用集計データ","simpson.csv")],13:[("架空レビュー","reviews.csv")],14:[("大学祭の架空売上データ","festival.csv")]}
widgets={
8:'''<section class="lab"><h2>体験：フォームからCSVへ</h2><p>架空の読書記録を入力してください。入力はこのページ内のみで処理され、送信されません。</p><form id="reading-form"><label>書名（架空） <input name="title" required placeholder="例：架空の本A"></label><label>ページ数 <input name="pages" type="number" min="1" max="9999" required value="20"></label><label>分類 <select name="genre"><option>小説</option><option>研究</option><option>その他</option></select></label><button type="submit">記録を追加</button></form><div class="table-wrap"><table><thead><tr><th>書名</th><th>ページ数</th><th>分類</th><th>操作</th></tr></thead><tbody id="reading-rows"></tbody></table></div><p id="reading-info" role="status">まだ記録はありません。</p><button id="export-reading" disabled>CSVを保存する</button></section>''',
10:'''<section class="lab"><h2>監査チャレンジ</h2><p>練習データをダウンロードし、AIの仮想回答「空欄は0、1時間は1分、最大値4500は削除、IDが同じ行はすべて削除する」を検証しましょう。</p><details><summary>確認のヒント</summary><p>空欄は未観測かもしれません。単位を揃える必要があります。4500の正誤は根拠なしには確定できません。重複は発生理由や記録単位の確認が必要です。</p></details></section>''',
11:'''<section class="lab"><h2>体験：同じ数字、異なる印象</h2><div class="toggle-row"><button id="axis0" aria-pressed="true">0から始める</button><button id="axis75" aria-pressed="false">75から始める</button></div><div id="bar-chart" class="bar-chart" role="img" aria-label="商品A 80 商品B 90の棒グラフ"></div><p id="axis-note" role="status"></p></section>''',
12:'''<section class="lab"><h2>体験：グループ構成比による逆転</h2><p>成功率は固定：簡単な案件 A 90%・B 80%、難しい案件 A 50%・B 40%。簡単な案件の割合を変えてください。</p><label>Aの簡単な案件割合 <strong id="a-pct"></strong><input id="a-share" type="range" min="0" max="100" step="1" value="14"></label><label>Bの簡単な案件割合 <strong id="b-pct"></strong><input id="b-share" type="range" min="0" max="100" step="1" value="91"></label><div id="sim-bars"></div><p id="sim-result" role="status"></p><p class="muted">全体成功率 = 簡単の割合 × 簡単の成功率 + 難しいの割合 × 難しいの成功率</p></section>''',
}
# prep: 20+35+25+15+5 =100
def lesson_page(i):
    title,q,refs,concept,practice,task,submit,check,prep=lessons[i-1]
    item=next(x for x in parts if x[2]<=i<=x[3])
    a,b,c,d=score(i)
    ss=f'基礎技能 {a}点・応用 {b}点'+(f'・検証 {c}点' if c else '') if i!=14 else '総合実技 15点（基礎実技6点・問題解決6点・条件変更3点）'
    dl=''.join(f'<li><a download href="data/{f}">{h(n)} <span class="file-type">{f.split(".")[-1].upper()}</span></a></li>' for n,f in downloads.get(i,[]))
    visual, worked = figures_for(i)
    body=f'''<div class="breadcrumb"><a href="index.html">授業トップ</a> / 第{i}回</div><div class="lesson-heading"><div class="eyebrow">第{i}回 · {h(item[1])}</div><h1>{h(title)}</h1><p class="question">{h(q)}</p><div class="meta"><span>100分</span><span>{sum(score(i))}点</span></div></div>
{visual}
<section class="intro-grid"><div><h2>今日理解すること</h2>{ul(concept)}</div><aside class="compact-card"><h2>事前学習</h2><p>{h(prep)}</p><h3>2026年度教材</h3>{links(refs)}</aside></section>
{worked}
<section><h2>授業の流れ</h2><div class="timeline"><div><b>20分</b><span>問い・概念の解説</span></div><div><b>35分</b><span>実験・問題解決</span></div><div><b>25分</b><span>必須操作の実習</span></div><div><b>15分</b><span>検証・議論</span></div><div><b>5分</b><span>振り返り</span></div></div><ol class="steps">{''.join('<li>'+h(x)+'</li>' for x in practice)}</ol></section>
{widgets.get(i,'')}
{f'<section><h2>練習用資料</h2><p>教材データは架空です。実際の学生データは含みません。</p><ul class="resource-list">{dl}</ul></section>' if dl else ''}
<section class="assignment"><div class="section-head"><h2>課題</h2><span class="points">{sum(score(i))}点</span></div><p class="lead">{h(task)}</p><h3>提出物</h3><p>{h(submit)}</p><h3>確認・評価</h3><p>{h(check)}</p><p><strong>配点：</strong>{ss}</p><p>提出先・期限：Moodleの指示を確認。AI利用を明記し、根拠・確認方法・変更箇所を必要に応じて記録してください。基本技能確認では担当教員の指示に従います。</p></section>
<section><h2>振り返り</h2><p>今日扱った問いについて、最初の考えと、実習後に変わった点を一つずつメモしましょう。</p><label class="done"><input type="checkbox" data-week="{i}"> この回の復習を完了（このブラウザにのみ保存）</label></section>
<div class="pager">{f'<a href="{filename(i-1)}">前の授業</a>' if i>1 else '<a href="index.html">授業トップ</a>'}{f'<a href="{filename(i+1)}">次の授業</a>' if i<14 else '<a href="assignments.html">課題一覧</a>'}</div>'''
    (D/filename(i)).write_text(shell(title,i,body),encoding='utf-8')
for i in range(1,15):lesson_page(i)
groups=''
for roman,title,a,b in parts:
    groups+=f'<section class="module"><h2><span>第{roman}部</span> {title}</h2><div class="course-grid">'
    for i in range(a,b+1):
        title,q,*_=lessons[i-1]
        groups+=f'<a class="course-card" href="{filename(i)}"><div class="course-top"><span>第{i}回</span><span data-indicator="{i}" class="completion"></span></div><h3>{h(title)}</h3><p>{h(q)}</p></a>'
    groups+='</div></section>'
home=f'''<div class="hero"><div class="eyebrow">北星学園大学 · 2027年度</div><h1>AI時代の<br>情報・人間・社会</h1><p>情報技術によって世界はどう変わるのか。<br>Word・Excel・生成AIを使い、その問いを自分で確かめる。</p><div class="hero-actions"><a class="primary" href="week01.html">第1回の授業へ</a><a class="secondary" href="guide.html">授業の進め方・評価</a></div></div><div class="course-summary"><div><strong>14</strong><span>授業回</span></div><div><strong>100</strong><span>分／回</span></div><div><strong id="progress-text">0 / 14</strong><span>復習完了（端末内の記録）</span></div></div><div class="progress-track"><span id="progress-bar"></span></div><section class="overview"><h2>この授業で身につける力</h2><p>基本操作を確実に実行し、データやAIの社会的な意味を理解し、結果を検証して自分の問題を解決する力を身につけます。</p><p>旧教材の「余談」を中心に再編した2027年度の計画案です。<a href="{OLD}">2026年度の授業資料</a>も参照できます。</p></section>{groups}'''
(D/'index.html').write_text(shell('授業トップ','home',home),encoding='utf-8')
guide='''<div class="breadcrumb"><a href="index.html">授業トップ</a> / 授業の進め方</div><h1>授業の進め方・評価</h1><p class="lead">操作そのものだけではなく、情報が社会と人間に何をもたらすかを問い、道具を使って検証します。</p><section><h2>授業の構成</h2><p>100分×14回。原則は概念20分、問題解決35分、基礎技能25分、検証15分、振り返り5分。必要に応じて実習時間を調整します。授業外学習は各回平均4時間を目安に、指定教材・旧教材・応用課題・復習を行います。</p><h3>AI利用のルール</h3><ul><li>学習・応用課題では原則利用可。操作確認でAIを使わない場合は担当教員が指示します。</li><li>AIを利用した場合、任せた作業、確認根拠、自分で判断・変更した点を明記します。長い会話ログは不要です。</li><li>大学の個人アカウント情報、個人情報、学生の提出物、非公開の研究・大学資料を外部AIに入力しないでください。</li><li>特定の有料AIやプログラミング経験を必須としません。AIにアクセスできない場合は配布サンプルを使えます。</li></ul></section><section><h2>成績評価（計画案）</h2><div class="grade-bar"><span style="width:30%">30</span><span style="width:40%">40</span><span style="width:15%">15</span><span style="width:15%">15</span></div><div class="table-wrap"><table><thead><tr><th>評価項目</th><th>点</th><th>評価すること</th></tr></thead><tbody><tr><td>基本操作の到達度</td><td>30</td><td>第1〜13回：指定操作を本人が実行できる</td></tr><tr><td>実験・問題解決</td><td>40</td><td>第1〜13回：目的に応じた成果物と説明</td></tr><tr><td>検証・応用能力</td><td>15</td><td>第5・10・11・12・13回：各3点、根拠・確認・修正</td></tr><tr><td>最終課題</td><td>15</td><td>第14回：基礎実技6点、問題解決6点、条件変更3点</td></tr></tbody></table></div><p>基礎技能は指定項目を確認し、必要に応じて再実習を行います。応用課題は目的の達成・根拠の明確さ・説明や再現性を評価します。考え方や意見の方向、有料サービスの使用、見栄えそのものは成績に反映しません。</p><p>2026年度共通ルールでは、出席回数自体を得点化せず、欠席4回までが単位認定資格の条件でした。正式な2027年度の履修・遅延・再確認の取扱いは授業開始時に確定します。</p></section><section><h2>共通シラバスへの対応</h2><div class="table-wrap"><table><thead><tr><th>項目</th><th>扱う回</th></tr></thead><tbody>'''+''.join(f'<tr><td>{h(a)}</td><td>{h(b)}</td></tr>' for a,b in [('PC設定、Windows、メール、文字入力','第1〜2回'),('ファイル、クラウド、WWW、Teams、Moodle','第1〜3・8回'),('Word基本・図表・長文・応用','第4〜7回'),('Excel入力・表・編集','第8〜10回'),('グラフ・複合グラフ','第11回'),('並べ替え・フィルタ・ピボットテーブル','第12回'),('数式・関数・相対／絶対参照','第13回'),('社会とデータ・AI、倫理・情報セキュリティ','第1〜14回'),('総復習・応用','第14回')])+'''</tbody></table></div><p>2026年度の共通シラバスと『授業のてびき』を参照して再設計しています。2027年度の正式規定、教科書、開講日程は未確定です。INFOSSの詳細な指定範囲・修了基準はMoodleで告知します。</p></section>'''
(D/'guide.html').write_text(shell('授業の進め方・評価','guide',guide),encoding='utf-8')
rows=''
for i,(title,q,refs,concept,practice,task,submit,check,prep) in enumerate(lessons,1):
    rows+=f'<tr><td><a href="{filename(i)}">第{i}回</a></td><td><strong>{h(title)}</strong><p>{h(task)}</p></td><td>{sum(score(i))}</td></tr>'
(D/'assignments.html').write_text(shell('課題一覧','assignments',f'<div class="breadcrumb"><a href="index.html">授業トップ</a> / 課題一覧</div><h1>課題一覧</h1><p class="lead">各回の課題・提出物・確認点は詳細ページを参照してください。期限はMoodleに掲載します。</p><div class="table-wrap"><table><thead><tr><th>回</th><th>課題</th><th>点</th></tr></thead><tbody>{rows}<tr><td colspan="2"><strong>合計</strong></td><td>100</td></tr></tbody></table></div>'),encoding='utf-8')
assert [sum(score(i)[j] for i in range(1,15)) for j in range(4)]==[30,40,15,15]
