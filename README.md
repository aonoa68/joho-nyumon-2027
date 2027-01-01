# 情報入門 2027年度

北星学園大学・情報入門（担当：小野原彩香）の2027年度版授業教材です。生成AI時代の検証・判断・問題設定を中心に再設計しています。正式な日程・提出期限・指定教材はMoodleで確認してください。

- 2027年度版：https://aonoa68.github.io/joho-nyumon-2027/
- 2026年度版：https://aonoa68.github.io/joho-nyumon/ （別リポジトリで維持）

## 教材の更新

`lessons.py`・`figures.py`・`build.py` を編集し、リポジトリのルートで Python 3 を使用して `python3 build.py` を実行します。静的HTMLを `docs/` に生成します。CSS・JavaScript・演習データも `docs/` 内にあります。

GitHub Pages は main ブランチの /docs を公開元として使用します。`git push origin main` がそのまま公開になります。

## 公開の手順（門番）

    bash publish.sh            # 点検だけ
    bash publish.sh --push     # 点検に通ったら公開
    bash install_hooks.sh      # 一度だけ。以後 git push のたびに点検が走る

`check_before_publish.py` が次を見ます。重大な指摘があれば公開を止めます。

1. `build.py` を一時コピーで走らせ直し、`docs/` と1バイトも違わないか（手で直していないか）
2. `公開前の台帳.md` に照らして、裏を取っていない記述が但し書きなしで公開されていないか
3. 一度直した表記（ClimatView・英語版URLなど）が復活していないか
4. `docs/examples/*.xlsx` が、いまの仕様から作り直したものと中身が同じか
5. 完成見本の出典が `docs/data/sources.txt` に載っているか

## 実資料版（2026-12-28）
全14回の資料・図表・課題を公開一次資料と実測統計に更新。配布データの転記、出典・定義、図表は `real_materials.py` に集約。元の概念と共通シラバス対応・配点は維持。データ一覧は `docs/data/sources.txt`。外部画像はNASA出典に直接リンク。各回の資料は作成時点の内容で固定したものであり、最新案内ではありません。

## 自習対応版（2026-12-29）
全回の操作チュートリアル、実データでの練習例、課題の進め方、提出前チェックを `tutorials.py` に追加。第3回の実ファイル6点へのリンク、第9回の国内求人5件の固定要約、第1・3・9・10・13回のCSVひな形を提供。2026年度教材へのリンクは補足とし、配点と基本操作の到達目標を維持。大学認証・提出・印刷等は学内の正式案内に従う。

## 初学者操作画面・別データ完成見本版
全14回に、操作の順序・確認方法、Microsoft公式サポートの実画面（出典付き外部参照）、別の実資料で作成した完成見本を追加。Word 6点・Excel 9点・補助データを `docs/examples/` に掲載。Officeの版・表示言語により画面が異なる。見本は課題の解答ではない。
再生成用：`make_examples.py`（Python/docx）、`make_example_workbooks.py`（Python/openpyxl）、`practice_examples.py`、`example_inputs/`。HTMLは `python3 build.py` で更新。

Excelの見本は `python3 make_example_workbooks.py --out DIR` で作り直し、`python3 check_example_workbooks.py DIR` で公開済みと中身が同じかを確かめます（セル・書式・列幅・グラフ・ピボットを突き合わせ、1,117セルが一致）。もとの `make_example_workbooks.mjs` は `@oai/artifact-tool`（npmに無い）に依存していて動かないため、記録として残してあります。複合グラフの後処理だった `fix_example_combo.py` も、openpyxl 版では不要です。

### 2027年度版：再検証後の修正
第5回の比較表を4列5行に統一し、NASAの教材内画像・原出典を追加。第8回の転記フォームは日付・形式・重複・原表との一致を検査し、異なる3日を保存する。第1・2・3・7・8・11・12・14回はMicrosoft公式画面への参照と段階別の確認を追加（学内端末の撮影ではない）。公開版のUIをテストし、実際のWindows/Office、学内認証・Moodle提出、学生本人の操作時間と独力完遂は別途確認が必要。学生対象の試行は第1・3・8・11・12・14回を中心に、完遂率・時間・誤操作・参照回数・停止箇所を記録する。2026年度版は別リポジトリのまま変更しない。

図中心の表示は `visual_lessons.py` と `docs/assets/style.css` で管理する。再生成には Python の lxml が必要（`python -m pip install lxml`）。見本画像は既存の見本を LibreOffice で表示した抜粋。
