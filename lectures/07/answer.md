# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text

```

- STEP 4 の apply の最後の行：
- STEP 4 の `cloudfront_distribution_id`：
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text

```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：基礎 / 実装 / 発展1 / 発展2
- やったこと：
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
- AI ツールを使った箇所と、自分で確かめた範囲：
- 気づき・疑問：

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
  - 変更したところ：`simplechat/lambda/index.py` の `request_payload` に、システムプロンプト（`"system"`）を 1 つ加えました。内容は「日本語で、要点を 3 文以内で簡潔に答える」です。`maxTokens`・`temperature` など、ほかの生成の設定は変えていません。
  - 理由：Nova Lite は、短い質問にも長い回答を返しがちです。料金は出力トークン数に比例し、応答時間も出力の長さでほぼ決まります。そこで、回答を短くすることで、1 回あたりの出力トークン（＝推論の料金）と応答時間を減らせるかを確かめます。`maxTokens` を下げる方法もありますが、それでは回答が途中で切れてしまいます（`stopReason` が `max_tokens` になる）。システムプロンプトなら、短くても文として完結した回答にできます。
  - Bedrock の Nova の `invoke_model` の形式では、システムプロンプトは `messages` とは別の `system` フィールド（`[{"text": ...}]`）で渡します。会話の履歴（`conversationHistory`）や画面とのやりとりの形は変わりません。
  - デプロイ前の確認：Bedrock の呼び出しを偽物に差し替えて `lambda_handler` を手元で実行し、送られるペイロードに `system` が入ること、`messages` の並び（user → assistant → user）と `inferenceConfig` が変わっていないこと、200 が返ることを確かめました。
- plan の差分（最後の行と、変わるリソース）：
  - 予想：`Plan: 0 to add, 1 to change, 0 to destroy.`。変わるのは `aws_lambda_function.chat` の `source_code_hash` だけ（update in-place）で、環境変数・IAM・API Gateway・CloudFront は変わらないはずです。
  - 実際の結果【デプロイ後に記入。`terraform show -no-color day7.tfplan | sed ...` の結果から貼る】：

```text

```

- 変更の前後の結果（同じ質問での違い）：
  - 比べ方：変更の前後で、画面から同じ質問（新しい会話で「LoRAとは何ですか？」）を送り、Lambda のログの `Bedrock response:` の行の `usage`（`inputTokens`・`outputTokens`）と `stopReason`、`REPORT` の行の `Duration` を比べます。
  - 予想：システムプロンプトの分だけ `inputTokens` が 30〜40 程度増え、`outputTokens` と `Duration` は減ります。料金は出力の単価のほうが高いので、出力が減れば 1 回あたりの料金も下がるはずです。

| | 変更前 | 変更後 |
|---|---|---|
| `inputTokens` | 【記入】 | 【記入】 |
| `outputTokens` | 【記入】 | 【記入】 |
| `stopReason` | 【記入】 | 【記入】 |
| `Duration`（コールドスタートの行は除く） | 【記入】 | 【記入】 |
| 回答の様子 | 【記入】 | 【記入】 |

- 戻し方と、戻した結果：
  - 戻し方：リポジトリ直下で `git diff simplechat/lambda/index.py` で変更点を確かめ、`git restore simplechat/lambda/index.py` で戻します（コミット後なら `git restore --source=lec07-start simplechat/lambda/index.py`）。そのあと `simplechat/terraform` で `terraform plan -out=day7.tfplan` を実行し、ふたたび `aws_lambda_function.chat` の `source_code_hash` だけが変わる（`0 to add, 1 to change, 0 to destroy`）ことを確かめてから `terraform apply day7.tfplan` で適用します。`terraform.tfvars` は変えていないので、戻す必要はありません。
  - 戻した結果【記入：plan の最後の行と、同じ質問で回答の長さが元に戻ったか】：

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
- API の仕様（認証・リクエストとレスポンスの形）：
- API キーの渡し方：
- 観測した失敗と、その原因・修正の根拠：
- 動作の結果（Lambda のログなど）：
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
- 2-1 Green の変更：
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
- 2-1 切り替えたか、切り戻したか、その理由：
- 2-1 切り戻しにかかった時間：
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
- 2-2 使った AI と、指示（貼り付け）：
- 2-2 ① デプロイの報告と、自分の判断：
- 2-2 ② カナリアの状況の報告と、自分の判断：
- 2-2 ③ 切り替えの報告と、自分の判断：
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済 / 後で行う（予定の時期：　　）
- `terraform destroy` の最後の行：
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：
