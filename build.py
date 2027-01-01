from pathlib import Path
from html import escape as h
import json
from lessons import lessons
from real_materials import figures_for, apply_lessons, downloads, sources_html, write_data, SOURCES
from practice_examples import beginner, completed, screens, SC
from visual_lessons import keypoints, route, concept as concept_figure, fold, previews
from tutorials import tutorial_for, revise_lessons, write_tutorial_files, EXTRA_DOWNLOADS, JOBS, JOB_DATE
lessons=revise_lessons(apply_lessons(lessons))
for i, extra in EXTRA_DOWNLOADS.items():
    downloads[i] += extra
SOURCES[9] += [(r[1]+'：'+r[2],r[5],f'{r[3]}。公開募集要項の{r[6]}を要約。確認日：{JOB_DATE}。募集終了後も教材として使用。') for r in JOBS]
write_data()
write_tutorial_files()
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
    return f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="北星学園大学 情報入門 2027年度 授業資料・演習・課題"><title>{h(title)}｜情報入門 2027</title><link rel="stylesheet" href="assets/style.css?v=2027-visual-2"><script defer src="assets/main.js?v=2027-visual-2"></script></head><body><a class="skip" href="#main">本文へ移動</a><header class="topbar"><button id="menu" aria-expanded="false" aria-controls="sidebar">☰ メニュー</button><a class="brand" href="index.html"><span class="mark">情</span><span>情報入門 <small>2027年度</small></span></a><a class="old-link" href="{OLD}">2026年度版</a></header><div class="layout"><aside id="sidebar" class="sidebar" aria-label="授業ナビゲーション"><div class="sidebar-inner"><label for="search">授業を検索</label><input id="search" placeholder="例：AI・Excel・倫理" type="search"><div id="nav-items">{nav(current)}</div><p class="muted tiny">北星学園大学<br>担当：小野原 彩香</p></div></aside><main id="main">{body}<footer>北星学園大学 情報入門 · 2027年度案<br><span>2026年度教材を基に再設計。正式な授業日程・提出期限・指定教材はMoodleで確認してください。</span></footer></main></div></body></html>'''
def ul(items):return '<ul>'+''.join(f'<li>{h(x)}</li>' for x in items)+'</ul>'
def links(refs):return '<ul class="resource-list">'+''.join(f'<li><a href="{OLD+url}">{h(name)}</a></li>' for name,url in refs)+'</ul>'
# University-facing setup guidance: 2026 Information Systems Division reference, latest via n-star.
SETUP_GUIDE='''<section id="office-setup"><h2>授業前の準備：大学アカウントでOfficeを使う</h2>
<p>北星学園大学では在学中、大学の契約でWord・Excel・PowerPoint等のMicrosoft 365 Appsを利用できます。学生本人が所有するPCにインストールするため、別途Officeを購入する必要はありません。自分のパソコン、インターネット接続、大学から配付されたアカウントを準備しましょう。2027年度の利用条件は最新の学内案内を優先します。</p>
<h3>大学公式の画面付きマニュアル</h3>
<ul class="resource-list"><li><a href="https://pota.hokusei.ac.jp/campusweb/top.do">n☆star（大学ポータル）</a>：ログイン→共有ファイル→23.情報システム課（学生対象）→Microsoft 365アプリのインストール手順を開きます。2026年度に配付された『01. Microsoft365アプリインストール手順.pdf』（30ページ）に相当する最新資料を確認しましょう。</li>
<li><a href="https://entry.hokusei.ac.jp/hgu/wp-content/uploads/2025/03/setup-06.pdf">Microsoft 365アプリ インストール手順（大学公式の公開PDF・2025年版）</a>：ログイン前でも見られる参考資料。2026年度版とボタン名が異なる箇所があります。</li>
<li><a href="https://cgw.hokusei.ac.jp/ipc/byod/">北星学園大学：BYODとパソコンの設定</a>：最新資料の配付場所、ICTサポートデスクの案内。</li>
<li><a href="https://support.microsoft.com/ja-jp/office/lifecycle/officeinstall/download-install-or-reinstall-microsoft-365-or-office-2024-on-a-pc-or-mac">Microsoft公式：PC・Macのインストール手順</a>（MacではWindows用のexeファイルは使用しません）。</li></ul>
<h3>Windowsでインストールする順番（2026年度資料に基づく）</h3>
<ol class="tutorial-steps"><li>ブラウザで<a href="https://pota.hokusei.ac.jp/campusweb/top.do">n☆star</a>を開き、画面右側にあるMicrosoft 365のリンクを選びます。Officeへの入口を開くためのポータル自体へのログインは不要です。</li>
<li>Microsoftのサインイン画面で大学のメールアドレス（学籍番号@hokusei.ac.jp）を入力します。既に個人用アカウントでログインしているなら、アカウントを切り替えるか、そのアカウントからサインアウトして大学メールで入り直します。パスワードは正規の認証画面だけに入力し、求められた認証を済ませます。</li>
<li>Microsoft 365の画面で「アプリ」を表示し、右上の「アプリをインストール」などを押します。「Microsoft 365 Apps」（Word・Excel等のデスクトップアプリ）を選択。Copilotアプリのインストールではありません。</li>
<li>Officeのインストーラーをダウンロードします。ダウンロードしたOfficeSetup.exeを確認し、大学マニュアルに従って右クリックから管理者として実行します。正規のMicrosoft配布ファイルであることを確認し、Windowsの確認画面が出た場合は許可します。インストールにかかる時間は約10〜30分が目安です。</li>
<li>完了後、スタートメニューからWordを起動し、大学メールでサインインします。Windowsに組織アカウントを追加する確認画面で「このアプリのみ」の選択肢がある場合は、大学の案内に沿ってそれを選びます。個人PC全体への組織アカウント登録を選ばないようにします。</li>
<li>Word・Excelをそれぞれ起動し、右上のアカウント表示が大学メールであることを確認。空白の文書・ブックを作ってローカルのファイルとして保存し、開き直せれば授業準備完了です。既に利用できる場合は再インストール不要です。</li></ol>
<h3>Macの場合</h3><p>同じ大学アカウントでMicrosoft 365にサインインしてMac用のインストーラーを取得します。ダウンロードしたpkgを開き、画面の指示に従ってインストール。FinderのアプリケーションからWord・Excelを起動して大学アカウントを確認します。詳しい画面は上のMicrosoft公式手順のMacの項目を参照してください。</p>
<h3>大学メール・Moodle・OneDriveの準備</h3><ul><li>大学メール：n☆starのMicrosoft 365からOutlookを開き、受信トレイが表示されることを確認します。大学メールを使用し、個人メールと混同しないでください。</li><li>Moodle：n☆starのMoodleへのリンクから大学アカウントでアクセスし、情報入門のコースを開きます。授業登録・開設前は表示されないことがあります。</li><li>OneDrive：Officeを先にインストールします。2026年度版『1-4.大学アカウントでのOneDrive同期設定.pdf』に相当する最新版を、n☆starの情報システム課の共有ファイルから確認します。個人用の同期設定がある場合は、既存のファイルの保存場所やバックアップを確認し、自己判断で削除・移動しないでください。同期設定の詳しい操作は<a href="week03.html">第3回</a>も参照しましょう。</li></ul>
<p>在学期間中の利用条件、PC設定の詳細は大学の最新案内で確認してください。インストールが進まない、アプリ利用資格が表示されない、大学アカウントが認証できない場合は、パスワードなどを他人に知らせず、<a href="https://cgw.hokusei.ac.jp/ipc/">ICTサポートデスク（A館2階）</a>へ相談してください。</p></section>'''
OFFICE_INTRO='''<section class="practice-example" id="first-setup"><h2>最初に：パソコンと大学アカウントの準備</h2><p>Officeを持っていない場合でも、大学の契約でWord・Excel等を利用できます。別途購入せず、大学のメールアドレスで設定しましょう。</p><ul class="resource-list"><li><a href="guide.html#office-setup">大学アカウントでOfficeをインストールする手順</a>（Windows・Mac）</li><li><a href="https://pota.hokusei.ac.jp/campusweb/top.do">n☆star：Microsoft 365・Moodleの入口</a></li><li><a href="https://entry.hokusei.ac.jp/hgu/wp-content/uploads/2025/03/setup-06.pdf">大学公式の画面付きPDF（2025年公開版）</a>。最新資料の取得場所は上の手順に記載しています。</li></ul><p>WordとExcelの起動、大学メールでのサインインを先に確認します。設定に問題がある場合は大学のICTサポートデスクへ相談しましょう。</p></section>'''
# Introduce three generative AI services while retaining the university-provided default.
AI_SERVICES='<a href="https://m365.cloud.microsoft/chat/">Microsoft 365 Copilot Chat（大学アカウント）</a>・<a href="https://chatgpt.com/">ChatGPT</a>・<a href="https://claude.ai/">Claude</a>'
AI_GUIDE='''<section id="ai-start"><h2>授業で使う生成AI：3つのサービスの違い</h2>
<p>この授業では Microsoft 365 Copilot Chat、ChatGPT、Claude のいずれを使っても構いません。初めて使う人は、北星学園大学のMicrosoft 365契約で利用できるCopilot Chatから始めましょう。ChatGPTとClaudeは任意の比較対象です。個人で有料プランを契約する必要はありません。</p>
<div class="table-wrap"><table><thead><tr><th>サービス（提供元）</th><th>アカウント・費用</th><th>授業での利用例・特徴</th><th>注意点</th></tr></thead><tbody>
<tr><td><a href="https://m365.cloud.microsoft/chat/">Microsoft 365 Copilot Chat</a>（Microsoft）</td><td>大学アカウント。2026年度の大学契約では利用可能。学生個人の追加契約は不要。</td><td>文章要約・質問・検索・Officeの操作相談。</td><td>大学アカウントは組織向けデータ保護（Enterprise Data Protection）。Office連携は契約による。</td></tr>
<tr><td><a href="https://chatgpt.com/">ChatGPT</a>（OpenAI）</td><td>個人向け無料プラン（大学契約とは別）。</td><td>質問・文章改善・翻訳・画像・データ分析。</td><td>無料プランの利用上限・データ利用設定に注意。</td></tr>
<tr><td><a href="https://claude.ai/">Claude</a>（Anthropic）</td><td>個人向け無料プラン（大学契約とは別）。</td><td>長文読解・文章分類・構成・コード・データの検討。</td><td>無料プランの利用上限・データ利用設定に注意。</td></tr></tbody></table></div>
<p>3つとも文章の生成・要約・翻訳・質問への回答などができます。表は授業で試せる例であり、特定のAIにしかできない機能や性能の順位を示すものではありません。同じサービスでもモデル、プラン、設定、時期により利用できる機能や回答が変わります（2026年12月確認）。</p>
<h3>Copilot Chatを大学アカウントで使う</h3>
<ol class="tutorial-steps"><li>Edge、Chrome、Safariなどのブラウザで <a href="https://m365.cloud.microsoft/chat/">https://m365.cloud.microsoft/chat/</a> を開きます。Officeのインストールは不要です。</li><li>大学のメールアドレス（学籍番号@hokusei.ac.jp）でサインインします。個人用Microsoftアカウントが表示されたら大学アカウントに切り替えます。パスワードと認証コードは正規の認証画面にだけ入力します。</li><li>プロフィールで大学アカウントであることを確認します。2026年度の案内では「Copilot Chat (Basic)」が目安でした。2027年度の表示・利用条件は大学の最新案内を優先します。</li><li>メッセージ入力欄に日本語で質問を書き、送信します。WordやExcel内のCopilotボタンや有料の追加ライセンスは必要ありません。</li></ol>
<h3>ChatGPT・Claudeを試す（任意）</h3>
<ol class="tutorial-steps"><li>上の表から公式サイトを開きます。ログインが求められたら、自分で利用規約やデータ利用設定を確認した上で利用します。大学のパスワード・認証コードを外部サービスに入力しません。</li><li>新しいチャットを開き、メッセージ欄に質問を入力して送信します。有料プランの案内が出ても契約する必要はありません。</li><li>使えない場合はCopilot Chatに戻ります。外部サービスのアカウント作成は必須ではありません。</li></ol>
<h3>同じ質問をして比べてみる</h3><p>例：新しいチャットを開き、同じ質問「Excelで空欄と0は平均を計算するときにどう違いますか。数値の例と計算式を示してください。」を2つ以上のAIに入力します（任意）。答え・計算条件・説明を比べ、実際にExcelで計算して確かめます。AI同士が一致しても正しいとは限りません。</p>
<p>どのサービスを使う場合も、氏名・学籍番号・パスワード・認証コード・他人の情報・学生の提出物・非公開資料は質問欄に入力しません。AIを使った提出物にはサービス名（モデル名が分かれば併記）、利用目的、独立した確認方法、自分の判断を記録します。利用できない場合は各回のAIを使わない代替手順で進められます。</p>
<p>参照：<a href="https://aonoa68.github.io/joho-katsuyo/week01-ai/">2026年度「情報活用」第1回 学内AIの使い方</a>・<a href="https://learn.microsoft.com/ja-jp/copilot/plan/copilot-overview">Microsoft公式：Copilotの種類と機能</a>・<a href="https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq">OpenAI公式：無料プラン（英語ページ）</a>・<a href="https://claude.com/ja/pricing">Anthropic公式：プランと機能</a>・<a href="'''+OLD+'''ai-verify/">2026年度「情報入門」AIの答えを確かめる方法</a>。</p></section>'''
AI_PROMPTS={
 1:('通知の比較','以下は大学が公開した通知の要約です。証明書の年内発送、問い合わせ・申請受付の年内終了、年始再開について、それぞれの日時と意味を3行の表にしてください。分からないことは不明と書き、推測しないでください。\n［ここに配布された university-notice.txt の公開通知要約を貼る］','自分の回答を先に書き、AIの回答を比較表D列へ。B列の元資料と照合しE・F列に記録する。受講確認メールや学籍番号はAIへ入力しない。'),
 2:('案内メールの改善','以下の公開通知をもとに、証明書が必要な卒業生向けの案内を考えてください。発送期限と申込期限は区別し、不明な条件は不明と書いてください。\n［公開通知の要約］','自分の文面を先に作り、AI案と原資料を照合。誤解を防ぐ改善点を自分で説明する。'),
 4:('訳の比較','以下の英文を日本語に訳してください。dignity、rights、freeの訳し方を説明してください。\n［配布資料の英語原文］','自分の訳と公式仮訳、AI訳を比較し、語の意味の違いを確かめる。'),
 6:('仮説の検討','AI導入で日米の賃金格差が縮むという仮説と、縮まないという仮説について、どんなデータがあれば検証できるか教えてください。','AIの案は候補。賃金差と因果効果を区別し、自分で反証条件を考える。'),
 10:('計算条件の確認','Excelで欠損値NAを0とする場合と、観測値だけを使う場合の平均はどう違いますか。使う数式と分母を説明してください。','配布CSVとExcelで独立に計算し、欠損・単位・件数を確認する。'),
 11:('記録したマクロをAIに直させる','次のコードは、Excelでグラフの軸を設定する操作を「マクロの記録」で記録したものです。軸の下限を45000に変えた版を作ってください。どの行を変えたか、その行が何をしているかも説明してください。\n［自分のExcelが記録したコードを貼る］','AIに渡すのは質問ではなく、自分の操作が記録されたコードそのもの。返ってきたコードを実行し、手で作った1枚目と値・見た目を突き合わせる。一致しなければどの行が原因かを1つ挙げる。貼るのは自分のExcelが記録したコードだけで、ファイルそのものや個人情報は貼らない。'),
 13:('文章分類の比較','次の8文について、猫・人間・場所への言及を1（あり）か0（なし）で文ごとに分類してください。複数分類可。猫は明示語または文脈で猫を指す表現、人間は人物への言及、場所は場所や位置への言及です。曖昧な箇所は理由も書いてください。\n［配布資料の公開原文8文］','自分の分類とAIの分類を列で分け、違いを分析する。'),
 14:('分析方法の検討','公開データから設定した条件に該当する件数をExcelで集計したいです。どの関数が使えますか。条件を一つ変えた時の確認方法も説明してください。\n［自分で設定した問い、変数、単位］','AIは方法の相談に使う。実際の集計・グラフ作成と条件変更は本人が行い、元データと照合する。'),
}
def ai_help(i):
    if i not in AI_PROMPTS:
        return '<p class="muted">AIを使って操作や用語を調べる場合：<a href="https://m365.cloud.microsoft/chat/">大学アカウントでCopilot Chatを開く</a>・<a href="guide.html#ai-start">ChatGPT・Claudeとの違いと使い方</a>。この回でAI利用は必須ではありません。</p>'
    title,prompt,verify=AI_PROMPTS[i]
    return '<section class="practice-example" id="ai-help"><h2>生成AIを使う場合</h2><p>'+AI_SERVICES+' のいずれかをブラウザで開きます。初めての人は大学アカウントでCopilot Chatを使いましょう。他の2つも任意で利用・比較でき、有料契約は不要です。<a href="guide.html#ai-start">3つの違いと初めて使う場合の手順</a></p><h3>'+h(title)+'：入力例</h3><pre class="practice-code"><code>'+h(prompt)+'</code></pre><p>［ ］は配布された公開資料などに置き換えてください（該当する場合）。'+h(verify)+'</p><p>AIが利用できない場合は、この回の配布例またはAIを使わない手順で進めてください。</p></section>'
widgets={
8:'''<section class="lab" id="weather-exercise"><h2>体験：実際の観測値をCSVへ</h2><p><a href="data/sapporo-weather.csv" download>配布CSVを開く</a>。自分で異なる3日を選び、日付・平均気温・降水量を1行ずつ転記します。元表に戻って照合できるよう、間違った項目だけを知らせます（正しい値は表示しません）。</p><form id="reading-form" novalidate><label>観測日 <input name="date" type="date" min="2025-01-01" max="2025-01-31" required aria-describedby="reading-feedback"></label><label>平均気温（°C、小数1桁） <input name="temp" type="text" inputmode="decimal" required placeholder="半角・小数1桁" aria-describedby="reading-feedback"></label><label>降水量（mm、原表どおり） <input name="precip" required inputmode="text" placeholder="小数1桁 または --" aria-describedby="reading-feedback"></label><button type="submit" id="reading-add">記録を追加・照合</button></form><p id="reading-feedback" role="alert" tabindex="-1"></p><div class="table-wrap"><table><thead><tr><th>観測日</th><th>平均気温 °C</th><th>降水量 mm</th><th>操作</th></tr></thead><tbody id="reading-rows"></tbody></table></div><p id="reading-info" role="status">まだ記録はありません。</p><div class="toggle-row"><button id="export-reading" disabled>3日分のCSVを保存する</button><button id="clear-reading" type="button" disabled>記録を全て消す</button></div><p>保存したCSVはエクスプローラーで右クリック→プログラムから開く→メモ帳で確認します。Excelで直接開くと0.0が0と表示される場合があります。Excelで上書き保存しないでください。</p><p class="muted" id="reading-storage">記録はこのブラウザ内だけに保存されます。共用PCではCSVを保存した後、記録を全て消してください。ブラウザの設定により保存できない場合は、ページを閉じる前にCSVを保存してください。</p><noscript><p>フォームを使うにはJavaScriptが必要です。配布CSVから選んだ3日をExcelで転記し、CSVで保存する方法でも取り組めます。</p></noscript></section>''',
10:'''<section class="lab"><h2>監査チャレンジ</h2><p>配布した観測データを開き、NAを0と扱う計算方針は妥当か検証します。華氏から摂氏への変換は (°F − 32) × 5/9。AIの判断は実際に取得するか、学生同士で比較してください。</p><details><summary>確認のヒント</summary><p>オゾンの非欠損件数とNAの件数はCOUNTとCOUNTAの差から確認する。NAは観測値0ではありません。日付は観測単位、単位は出典に戻って確認します。</p></details></section>''',
11:'''<section id="axis-exercise" class="lab"><h2>体験：同じ賃金統計、異なる印象</h2><p>OECD 2025年平均年間賃金（2025年価格、購買力平価換算ドル）</p><div class="toggle-row"><button id="axis0" aria-pressed="true">0ドルから始める</button><button id="axis75" aria-pressed="false">45,000ドルから始める</button></div><div id="bar-chart" class="bar-chart" role="img" aria-label="日本50183ドル 米国86977ドルの棒グラフ"></div><p id="axis-note" role="status"></p></section>''',
12:'''<section id="composition-exercise" class="lab"><h2>体験：A・F部門の構成比による逆転</h2><p>1973年BerkeleyのA・F部門の実際の合格率を固定し、A部門に応募する割合だけを変える反実仮想の計算です。初期値は実際の構成比を小数1桁に丸めています。先にExcelで自分の計算・根拠を記録してから照合してください。</p><details><summary>計算後に開く：構成比シミュレーター</summary><label>女性のA部門割合 <strong id="a-pct"></strong><input id="a-share" type="range" min="0" max="100" step="0.1" value="24.1"></label><label>男性のA部門割合 <strong id="b-pct"></strong><input id="b-share" type="range" min="0" max="100" step="0.1" value="68.9"></label><div id="sim-bars"></div><p id="sim-result" role="status"></p><p class="muted">合計合格率 = A部門の割合 × A部門合格率 + F部門の割合 × F部門合格率。変更後の割合は観測値ではありません。</p></details></section>''',
}
# The form's reference is generated from the same published CSV, never a separate manual copy.
import csv
with (D/'data/sapporo-weather.csv').open(encoding='utf-8-sig',newline='') as _weather:
    _reference={r['date']:[r['mean_C'],r['precip_mm_original']] for r in csv.DictReader(_weather)}
widgets[8]+='<script id="weather-reference" type="application/json">'+json.dumps(_reference,ensure_ascii=False)+'</script>'
# prep: 20+35+25+15+5 =100
def lesson_page(i):
    title,q,refs,concept,practice,task,submit,check,prep=lessons[i-1]
    item=next(x for x in parts if x[2]<=i<=x[3])
    a,b,c,d=score(i)
    ss=f'基礎技能 {a}点・応用 {b}点'+(f'・検証 {c}点' if c else '') if i!=14 else '総合実技 15点（基礎実技6点・問題解決6点・条件変更3点）'
    dl=''.join(f'<li><a download href="data/{f}">{h(n)} <span class="file-type">{f.split(".")[-1].upper()}</span></a></li>' for n,f in downloads.get(i,[]))
    visual, worked = figures_for(i)
    tutorial, final_check = tutorial_for(i)
    if i in (11,14):
        # Link directly to the type-preserving import, rather than making students search Week 8.
        tutorial=tutorial.replace("第8回の取り込み手順", '<a href="week08.html#operation-step-3">第8回の取り込み手順</a>').replace("第8回のCSV取り込み（型を指定する手順）", '<a href="week08.html#operation-step-3">第8回のCSV取り込み（型を指定する手順）</a>')
    body=f'''<div class="breadcrumb"><a href="index.html">授業トップ</a> / 第{i}回</div><div class="lesson-heading"><div class="eyebrow">第{i}回 · {h(item[1])}</div><h1>{h(title)}</h1><p class="question">{h(q)}</p><div class="meta"><span>100分</span><span>{sum(score(i))}点</span></div></div>
<nav class="lesson-jumps" aria-label="この回の目次"><a href="#materials">学ぶ</a><a href="#assignment">課題</a><a href="#downloads">資料</a><a href="#beginner">操作画面</a><a href="#tutorial-detail">詳しい手順</a><a href="#finished-example">完成見本</a><a href="#submission-check">提出前確認</a></nav>
<section class="lesson-key"><h2>今日の要点</h2>{keypoints(i)}</section>
<div id="materials" class="evidence-grid">{visual}{worked}</div>
{(OFFICE_INTRO+chr(10)) if i==1 else ""}
<div class="concept-visual">{concept_figure(i)}</div>
{fold("一次資料・データの出典",sources_html(i))}
<section id="task-route" class="task-route"><h2>課題の進め方</h2>{route(i)}</section>
<section id="assignment" class="assignment"><div class="section-head"><h2>課題</h2><span class="points">{sum(score(i))}点</span></div><p class="lead">{h(task)}</p><h3>提出物</h3><p>{h(submit)}</p><h3>確認・評価</h3><p>{h(check)}</p><p><strong>配点：</strong>{ss}</p><p>{("比較表の提出先・期限：Moodleの指示を確認。受講確認メールは本文に記載した担当教員へ送信。返信を待たずに比較表を提出する。" if i==1 else "提出先・期限：Moodleの指示を確認。")}AIを使った場合はサービス名・確認根拠・自分の判断を記録。実技は教員の指示に従います。<a href="guide.html#submit-guide">保存・提出の共通手順</a>も確認してください。</p></section>
{f'<section id="downloads"><h2>配布資料</h2><ul class="resource-list">{dl}</ul></section>' if dl else ''}
{widgets.get(i,'')}
<section id="beginner" class="visual-operations"><h2>操作画面を見る</h2><p class="muted">Microsoft公式の実画面。版・言語で表示が異なります。</p>{screens({1:["folders","formula"],2:["attach","word"],8:["types","csvsample"],11:["axisbounds","combo"],12:["pivotfields","pivotvalue"],14:["formula","combo"]}.get(i,SC[i][:2]),anchor=True)}{fold("その他の操作画面・操作ごとの確認",beginner(i).replace('id="beginner"','id="beginner-detail"'))}</section>
<section id="tutorial" class="visual-operations"><h2>操作手順</h2><p>順に作業する場合は詳しい手順に、入力例・数式・AIなしの比較例があります。</p>{fold("課題を解く詳しい手順・入力例",tutorial.replace('id="tutorial"','id="tutorial-detail"'))}{fold("生成AIを使う場合",ai_help(i))}</section>
<section id="finished-example" class="visual-example"><h2>完成見本</h2><p>課題とは別のデータです。形式を確認して、自分の課題を作りましょう。</p>{previews(i)}<ul class="resource-list">{''.join(f'<li><a download href="examples/{h(f)}">{h(label)}（{h(f.split(".")[-1].upper())}）</a></li>' for label,f in json.loads(Path("example_content.json").read_text())[str(i)]["files"] if f.endswith((".xlsx",".docx")))}</ul>{fold("見本の説明・別データ・出典",completed(i).replace('id="finished-example"','id="finished-example-detail"'))}</section>
{fold("授業内の実習・事前学習・2026年度の補足教材",'<h3>授業で行う操作</h3><ol class="steps">'+''.join('<li>'+h(x)+'</li>' for x in practice)+'</ol><h3>事前学習</h3><p>'+h(prep)+'</p>'+links(refs)+'<h3>概念の補足</h3>'+ul(concept))}
{final_check}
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
home=f'''<div class="hero"><div class="eyebrow">北星学園大学 · 2027年度</div><h1>AI時代の<br>情報・人間・社会</h1><p>情報技術によって世界はどう変わるのか。<br>Word・Excel・生成AIを使い、その問いを自分で確かめる。</p><div class="hero-actions"><a class="primary" href="week01.html">第1回の授業へ</a><a class="secondary" href="guide.html">授業の進め方・評価</a><a class="secondary" href="guide.html#office-setup">Office・大学アカウントの準備</a><a class="secondary" href="guide.html#ai-start">生成AIの選び方・使い方</a></div></div><div class="course-summary"><div><strong>14</strong><span>授業回</span></div><div><strong>100</strong><span>分／回</span></div><div><strong id="progress-text">0 / 14</strong><span>復習完了（端末内の記録）</span></div></div><div class="progress-track"><span id="progress-bar"></span></div><section class="overview"><h2>この授業で身につける力</h2><p>基本操作を確実に実行し、データやAIの社会的な意味を理解し、結果を検証して自分の問題を解決する力を身につけます。</p><p>各回は「要点・実資料 → 課題 → 操作画面・完成見本」の順で学びます。詳しい手順は必要に応じて開いてください。<a href="{OLD}">2026年度の授業資料</a>も参照できます。</p></section>{groups}'''
(D/'index.html').write_text(shell('授業トップ','home',home),encoding='utf-8')
guide='''<div class="breadcrumb"><a href="index.html">授業トップ</a> / 授業の進め方</div><h1>授業の進め方・評価</h1><p class="lead">操作そのものだけではなく、情報が社会と人間に何をもたらすかを問い、道具を使って検証します。</p><section><h2>授業の構成</h2><p>100分×14回。原則は概念20分、問題解決35分、基礎技能25分、検証15分、振り返り5分。必要に応じて実習時間を調整します。サイトの「画面で確認する基本操作」と「操作チュートリアル」で手順を確認し、「完成見本」で提出物の形式を確認してから配布資料を使い、最後に「提出前チェック」で成果物を確認します。授業外学習は各回平均4時間を目安に、指定教材・旧教材・応用課題・復習を行います。</p><h3>AI利用のルール</h3><p><a href="#ai-start">Copilot Chat・ChatGPT・Claudeの違いと使い方</a>。</p><ul><li>学習・応用課題では原則利用可。操作確認でAIを使わない場合は担当教員が指示します。</li><li>AIを利用した場合、任せた作業、確認根拠、自分で判断・変更した点を明記します。長い会話ログは不要です。</li><li>大学の個人アカウント情報、個人情報、学生の提出物、非公開の研究・大学資料を外部AIに入力しないでください。</li><li>特定の有料AIやプログラミング経験を必須としません。AIにアクセスできない場合も、各回の比較用例文、文字列判定、資料の独立確認のいずれかで実施できます。</li></ul></section>'''+AI_GUIDE+''''''+SETUP_GUIDE+'''<section id="submit-guide"><h2>実習の準備・保存・提出の共通手順</h2><p>PC操作が初めての方は<a href="week01.html#beginner">第1回の画面から始める</a>。ファイル操作は<a href="week03.html#beginner">第3回</a>、Excelの取り込みは<a href="week08.html#beginner">第8回</a>を参照。</p><ol class="tutorial-steps"><li>大学が案内した正規のMicrosoft 365・Moodleの入口から大学アカウントでログインします。パスワード・認証コード・学生の非公開資料をAIに送らないでください。</li><li>各回の「練習用資料・ひな形」のファイル名を押して取得します。ブラウザによっては表示されたファイルのメニューから保存できます。ダウンロードフォルダーを確認し、ドキュメント内に授業回ごとのフォルダーを作ります。</li><li>Word・Excelではファイル→名前を付けて保存を選び、Word文書（.docx）・Excelブック（.xlsx）を指定します。CSVはデータ交換用で、式や書式・複数シートを保存する提出用のブックとは区別してください。第8回の観測値CSVは原表記の確認にメモ帳を使い、Excelで上書き保存しないでください。</li><li>提出前にファイルを開き直し、名前・形式・内容・出典・個人情報が入っていないかを確認します。Moodleで該当する授業・課題を開き、提出ファイルの追加→ファイルを選択・アップロード→変更の保存→必要なら提出を確定。提出ステータスと期限を確認します。画面表示は大学の設定で異なります。</li><li>課題には、AIを利用した作業・元資料で確認したこと・自分で変更したことを記録してください。AIなしの比較方法も各回に掲載しています。提出前チェックは自分の確認専用で、Moodleへの提出にはなりません。</li></ol><p>操作途中で止まったら、該当回の「操作の道順と確認」を開き、直前の確認状態からやり直します。解決しない場合は、授業回・行った操作・表示されたエラー（個人情報を除く）を教員へ伝えてください。基本操作はWindowsのMicrosoft 365デスクトップ版に合わせた記載です。Mac、Web版、学内認証・印刷・Teams・INFOSSは利用環境によって名称や手順が異なるため、正式な学内設定や提出期限等はMoodleの指定に従ってください。</p></section><section><h2>成績評価（計画案）</h2><div class="grade-bar"><span style="width:30%">30</span><span style="width:40%">40</span><span style="width:15%">15</span><span style="width:15%">15</span></div><div class="table-wrap"><table><thead><tr><th>評価項目</th><th>点</th><th>評価すること</th></tr></thead><tbody><tr><td>基本操作の到達度</td><td>30</td><td>第1〜13回：指定操作を本人が実行できる</td></tr><tr><td>実験・問題解決</td><td>40</td><td>第1〜13回：目的に応じた成果物と説明</td></tr><tr><td>検証・応用能力</td><td>15</td><td>第5・10・11・12・13回：各3点、根拠・確認・修正</td></tr><tr><td>最終課題</td><td>15</td><td>第14回：基礎実技6点、問題解決6点、条件変更3点</td></tr></tbody></table></div><p>基礎技能は指定項目を確認し、必要に応じて再実習を行います。応用課題は目的の達成・根拠の明確さ・説明や再現性を評価します。考え方や意見の方向、有料サービスの使用、見栄えそのものは成績に反映しません。</p><p>2026年度共通ルールでは、出席回数自体を得点化せず、欠席4回までが単位認定資格の条件でした。正式な2027年度の履修・遅延・再確認の取扱いは授業開始時に確定します。</p></section><section><h2>共通シラバスへの対応</h2><div class="table-wrap"><table><thead><tr><th>項目</th><th>扱う回</th></tr></thead><tbody>'''+''.join(f'<tr><td>{h(a)}</td><td>{h(b)}</td></tr>' for a,b in [('PC設定、Windows、メール、文字入力','第1〜2回'),('ファイル、クラウド、WWW、Teams、Moodle','第1〜3・8回'),('Word基本・図表・長文・応用','第4〜7回'),('Excel入力・表・編集','第8〜10回'),('グラフ・複合グラフ','第11回'),('並べ替え・フィルタ・ピボットテーブル','第12回'),('数式・関数・相対／絶対参照','第13回'),('社会とデータ・AI、倫理・情報セキュリティ','第1〜14回'),('総復習・応用','第14回')])+'''</tbody></table></div><p>2026年度の共通シラバスと『授業のてびき』を参照して再設計しています。2027年度の正式規定、教科書、開講日程は未確定です。INFOSSの詳細な指定範囲・修了基準はMoodleで告知します。</p></section>'''
# Keep guidance in-place but place detailed instructions behind native disclosure.
from lxml import html as _html
_g=_html.fragment_fromstring(guide,create_parent='div')
def _guide_fold(id_, summary, short, keep_table=False):
    sec=_g.xpath(f'.//*[@id="{id_}"]')[0]
    children=list(sec)
    # Keep heading and, for AI, the comparison table visible.
    keep={children[0]}
    if keep_table:
        keep.update(x for x in children if 'table-wrap' in x.get('class',''))
    detail=_html.fragment_fromstring(fold(summary,''))
    box=detail.xpath('./div')[0]
    for x in children:
        if x not in keep: box.append(x)
    shortnode=_html.fragment_fromstring(short)
    sec.insert(1,shortnode)
    sec.append(detail)
_guide_fold('ai-start','ログイン方法・設定・比較の練習・出典','<div><p>大学契約のCopilot Chatを基本に、ChatGPT・Claudeも任意で利用できます。有料契約は不要です。</p><ol class="visual-route"><li><a href="https://m365.cloud.microsoft/chat/">Copilot Chatを開く</a></li><li>大学メールでログイン</li><li>質問・比較する</li><li>根拠を確認する</li></ol><p>個人情報・非公開資料は入力しない。</p></div>',True)
_guide_fold('office-setup','Windows・Macの詳しい設定、大学公式マニュアル','<div><p>大学アカウントでWord・Excelを利用できます。別途購入しないでください。</p><ol class="visual-route"><li><a href="https://pota.hokusei.ac.jp/campusweb/top.do">n☆starを開く</a></li><li>大学メールで認証</li><li>Microsoft 365 Appsをインストール</li><li>Word・Excelを起動</li></ol><p><a href="https://entry.hokusei.ac.jp/hgu/wp-content/uploads/2025/03/setup-06.pdf">大学公式の画面付きPDF（2025年）</a>　<a href="https://cgw.hokusei.ac.jp/ipc/byod/">最新の学内案内</a></p><div class="screen-grid"><figure class="screen-card"><a href="https://entry.hokusei.ac.jp/hgu/wp-content/uploads/2025/03/setup-06.pdf#page=13"><img src="assets/previews/office-13.webp" alt="Officeのインストールを選ぶ実画面"></a><figcaption>Officeのインストールを選択（大学公式PDF p.13）</figcaption></figure><figure class="screen-card"><a href="https://entry.hokusei.ac.jp/hgu/wp-content/uploads/2025/03/setup-06.pdf#page=16"><img src="assets/previews/office-16.webp" alt="Microsoft 365のインストール進行画面"></a><figcaption>インストール完了まで待つ（同 p.16）</figcaption></figure></div><p class="muted tiny">2025年公開版から操作画面を抜粋。最新の画面は大学の案内を確認してください。</p></div>')
_guide_fold('submit-guide','保存・提出の詳しい手順とトラブル対応','<div><ol class="visual-route"><li>資料をダウンロード</li><li>Word／Excelで作業</li><li>.docx／.xlsxで保存</li><li>Moodleで提出を確認</li></ol><p>提出期限はMoodleで確認。CSVでの提出は指定がある場合のみ。</p></div>')
guide=''.join(_html.tostring(x,encoding='unicode',method='html') for x in _g)
(D/'guide.html').write_text(shell('授業の進め方・評価','guide',guide),encoding='utf-8')
rows=''
for i,(title,q,refs,concept,practice,task,submit,check,prep) in enumerate(lessons,1):
    rows+=f'<tr><td><a href="{filename(i)}">第{i}回</a></td><td><strong>{h(title)}</strong><p>{h(task)}</p></td><td>{sum(score(i))}</td></tr>'
(D/'assignments.html').write_text(shell('課題一覧','assignments',f'<div class="breadcrumb"><a href="index.html">授業トップ</a> / 課題一覧</div><h1>課題一覧</h1><p class="lead">各回の課題・提出物・確認点は詳細ページを参照してください。期限はMoodleに掲載します。</p><div class="table-wrap"><table><thead><tr><th>回</th><th>課題</th><th>点</th></tr></thead><tbody>{rows}<tr><td colspan="2"><strong>合計</strong></td><td>100</td></tr></tbody></table></div>'),encoding='utf-8')
assert [sum(score(i)[j] for i in range(1,15)) for j in range(4)]==[30,40,15,15]
