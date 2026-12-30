<!-- language: ja -->

# 私のプロジェクトに共通する開発規約（図解）

データを集め、整理し、公開する。そこで大切なのは、見た目が正しいだけでなく、誰でも根拠を確かめ、後から直せることです。このページはその考え方を図解した学習用の案内です。正式な規約そのものではありません。

## 1. 一つの正本から、さまざまな形へ

<div class="guide-diagram" role="group" aria-label="原資料から正本を作り、複数の用途へ展開する">
  <div class="guide-node"><strong>原資料</strong><span>Excel・文献・公開データ</span></div>
  <div class="guide-arrow" aria-hidden="true">↓</div>
  <div class="guide-node guide-key"><strong>正本（マスター）</strong><span>観測値・出典・単位・不確かな点を保存</span></div>
  <div class="guide-arrow" aria-hidden="true">↓</div>
  <div class="guide-branches">
    <div class="guide-node"><strong>Web</strong><span>人が見る</span></div>
    <div class="guide-node"><strong>CSV</strong><span>表計算で分析</span></div>
    <div class="guide-node"><strong>JSON</strong><span>プログラムで利用</span></div>
  </div>
</div>

同じ情報を別々に手で直すと、不一致が生まれます。正本を一つにして、用途に応じた形式を生成するのが「One Source, Multi Use」です。表示のために原資料の値を失わないことも大切です。

## 2. AIと人間が協働して品質を確認する

<div class="guide-diagram" role="group" aria-label="開発、検査、独立確認、人間の判断、公開、改善の流れ">
  <ol class="guide-process">
    <li><strong>構築</strong><span>人間が目的を決め、AIが実装を支援</span></li>
    <li><strong>自動検査（CI）</strong><span>あらかじめ決めた項目を機械で確認</span></li>
    <li><strong>カウンターチェック・監査</strong><span>別の視点で内容と根拠を確認</span></li>
    <li><strong>人間の受入判断</strong><span>確認結果と残るリスクを踏まえて判断</span></li>
    <li><strong>公開（CD）</strong><span>承認範囲で成果物を配布・公開</span></li>
  </ol>
  <div class="guide-feedback"><strong>↺ フィードバック</strong><span>公開後に見つけた問題を調べ、修正し、次の検査へ生かす</span></div>
</div>

自動検査に合格しても、検査していない問題まで存在しないとはいえません。変更の重要さに応じて人手や独立検証を組み合わせる考え方です。これは品質保証の学習用モデルであり、すべてのリポジトリが同じ工程を実装済みであることを示すものではありません。

## 3. 開発で大切にすること

| 考え方 | なぜ大切か |
| --- | --- |
| 読めるコード | 将来の自分や他の人が理解して直せる |
| 出典と不確実性 | 事実と推測を区別し、原資料に戻れる |
| 役割を分ける | データや外部サービスが変わっても修正範囲を限定できる |
| 版と履歴 | どの規約・データ・変更を採用したか追跡できる |
| 利用条件 | 公開されていても再利用できるとは限らない |

## 4. もっと詳しく知るには

説明は概要です。各プロジェクトが採用する版は個別に決まり、過去の作業への一律適用は行いません。規約の正式な内容・承認状態・設計理由・変更履歴は、次の原文を確認してください。

<!-- language: en -->

# Shared development standards for my projects (visual guide)

Collecting, organizing and publishing data is more than making it look right: people should be able to verify its evidence and correct it later. This is an educational guide, not the normative standards themselves.

## 1. One authoritative source, many uses

<div class="guide-diagram" role="group" aria-label="Original materials become an authoritative source with multiple outputs">
  <div class="guide-node"><strong>Original materials</strong><span>Spreadsheets, literature, public data</span></div>
  <div class="guide-arrow" aria-hidden="true">↓</div>
  <div class="guide-node guide-key"><strong>Authoritative source</strong><span>Preserve values, provenance, units and uncertainties</span></div>
  <div class="guide-arrow" aria-hidden="true">↓</div>
  <div class="guide-branches">
    <div class="guide-node"><strong>Web</strong><span>For readers</span></div>
    <div class="guide-node"><strong>CSV</strong><span>For analysis</span></div>
    <div class="guide-node"><strong>JSON</strong><span>For software</span></div>
  </div>
</div>

Manually editing multiple copies introduces inconsistencies. One Source, Multi Use means generating different outputs from one authoritative source without losing original values for presentation.

## 2. Humans and AI collaborate on quality

<div class="guide-diagram" role="group" aria-label="Development, testing, independent checks, human decision, publication and improvement">
  <ol class="guide-process">
    <li><strong>Development</strong><span>Humans set objectives; AI helps implement them</span></li>
    <li><strong>Automated checks (CI)</strong><span>Machines run predefined tests</span></li>
    <li><strong>Counter-check and audit</strong><span>Check results and evidence from a separate perspective</span></li>
    <li><strong>Human acceptance decision</strong><span>Consider verification results and remaining risks</span></li>
    <li><strong>Publication (CD)</strong><span>Distribute or release within the approved scope</span></li>
  </ol>
  <div class="guide-feedback"><strong>↺ Feedback</strong><span>Investigate issues after release, correct them and improve future tests</span></div>
</div>

Passing automated tests does not establish that untested problems are absent. Human and independent checks can be combined in proportion to the importance of a change. This is an educational quality-assurance model, not a claim that every repository has implemented all these steps.

## 3. What matters in development

| Principle | Why it matters |
| --- | --- |
| Readable code | Future maintainers can understand and fix it |
| Provenance and uncertainty | Distinguish facts from estimates and trace original sources |
| Separate responsibilities | Limit the impact of changes to data or external services |
| Versions and history | Trace the adopted standards, data and changes |
| Terms of use | Publication does not automatically grant reuse rights |

## 4. Learn more

This guide is a summary. Each project adopts a version separately, without blanket retroactive application. Consult the original documents for normative content, approval status, design rationale and history.

