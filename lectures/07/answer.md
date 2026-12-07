# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：`Plan: 36 to add, 0 to change, 0 to destroy.`
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：`Apply complete! Resources: 36 added, 0 changed, 0 destroyed.`
- STEP 4 の `cloudfront_distribution_id`：`E1V8NZ297JXM3F`
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：`HTTP/2 401`
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-07T05:20:06.761000+00:00 2026/12/07/[$LATEST]e38702dcc1414e30863a2045ffd821cc Using model: us.amazon.nova-lite-v1:0
2026-12-07T05:20:12.425000+00:00 2026/12/07/[$LATEST]e38702dcc1414e30863a2045ffd821cc Bedrock response: {"output": {"message": {"content": [{"text": "LoRA（Low-Rank Adaptation）は、大規模言語モデルのパラメータを効率的に更新するための技術です。従来の方法では、モデル全体のパラメータを更新することで大きな計算コストとメモリ消費がかかりますが、LoRAはモデルの特定の部分のみを更新することで、これらの問題を軽減します。\n\n### 主な特徴\n\n1. **低ランク行列近似**:\n   - モデルの重み行列を低ランク行列の積に近似します。これにより、パラメータ数を大幅に削減できます。\n\n2. **効率的な学習**:\n   - 学習過程で、低ランク行列のパラメータのみを更新することで、計算コストとメモリ使用量を大幅に削減できます。\n\n3. **転移学習の容易性**:\n   - 新しいタスクに適応する際に、モデルの既存の重みを大きく変更することなく、低ランク行列のみを調整できるため、転移学習が容易になります。\n\n### 応用例\n\n- **自然言語処理**: テキスト生成、文章要約、機械翻訳などのタスクに適用されています。\n- **カスタマイズ**: 特定の分野や用途にモデルをカスタマイズする際に有効です。\n\n### 利点\n\n- **計算効率**: モデルの更新にかかる計算コストが低減されます。\n- **メモリ効率**: 必要とされるメモリが少なくて済むため、より大規模なモデルの実装が可能になります。\n- **転移学習の容易性**: 新しいタスクにモデルを適応させるのが容易です。\n\nLoRAは、大規模モデルの有効活用と柔軟なカスタマイズを可能にする技術として注目されています。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 6, "outputTokens": 419, "totalTokens": 425, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-07T05:20:12.441000+00:00 2026/12/07/[$LATEST]e38702dcc1414e30863a2045ffd821cc REPORT RequestId: 7e2a7c88-e25e-4061-9a73-49ce96f7d956	Duration: 7532.92 ms	Billed Duration: 7923 ms	Memory Size: 128 MB	Max Memory Used: 92 MB	Init Duration: 389.59 ms
```

- 気づき・疑問：
  - plan を読むことで、apply する前に「どのアカウントに・何が・どんな権限で」作られるかを確かめられた。36 個のリソースがすべて作成（add）だけで、削除や置き換えがないことを確認してから適用したので、安心して実行できた。
  - Lambda の権限は `bedrock:InvokeModel` と `bedrock:InvokeModelWithResponseStream`（と共有の Bedrock 用の `sts:AssumeRole`）だけに絞られており、必要な分だけを許可する作りになっている。
  - ログインせずに API を呼ぶと 401 が返り、Lambda のログには何も出なかった。認証は Lambda ではなく API Gateway（Cognito のオーソライザー）で行われていることが、ログからも分かった。
  - 自分のアカウントでは Bedrock がまだ使えず（`ThrottlingException`）、ログに `Switching to the shared Bedrock role` が出て、運営の共有の Bedrock に切り替わっていた。最初の呼び出しは、この切り替えとコールドスタートのために 7.5 秒かかった。
  - 疑問：Codespace を止めても AWS の料金は止まらない。消し忘れを防ぐために、実務ではどのような仕組み（予算のアラートや、タグによる一覧など）を使うのか。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：実装（基礎・実装まで）
- やったこと：
  - 演習：Codespaces から AWS に SSO でログインし、state 用の S3 バケットを作って、Terraform で simplechat をデプロイした（plan を読んでから apply）。画面にログインして質問し、ログインしない API 呼び出しが 401 になることと、Lambda のログを確かめた。
  - 基礎：動作・公開範囲・構成を確かめ、ログのトークン数から推論の月額を試算した（下の「基礎の記録」）。
  - 実装：`index.py` にシステムプロンプトを 1 つ加えて再デプロイし、同じ質問で変更前後のトークン数・応答時間・回答を比べた。そのあと元に戻して再デプロイし、元の動作に戻ったことを確かめた（下の「実装の記録」）。
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - **動作**：2026-12-07 05:20（UTC）に「LoRAとは何ですか？」を送り、回答が返った。使ったモデルは `us.amazon.nova-lite-v1:0`（自分のアカウントでは使えなかったため、共有の Bedrock 経由）。トークン数は入力 6・出力 419（`stopReason` は `end_turn`）。実行時間は、コールドスタートの回で 7532.92 ms（`Init Duration` 389.59 ms）、コールドスタートでない回で 1788.63 ms。メモリは 128 MB のうち 92 MB を使った。
  - **公開範囲**：
    - 画面の URL（CloudFront）：URL を知っていれば誰でも開けるが、画面が表示されるだけ。チャットを使うにはログインが必要。
    - API（API Gateway）：Cognito のトークンがないと 401 になる（`curl` で確認）。ログインしないと、質問を送ることも Bedrock を呼ぶこともできない。
    - サインアップ：画面からはできない。ログインできるのは `terraform.tfvars` の `allowed_emails` に書いたアドレス（自分だけ）。
    - S3 のバケット：一般公開は禁止されていて、CloudFront（OAC）からだけ読める。
  - **構成**（「演習で作るアプリ」の表の役割と、作られたリソースの対応）：

| 役割 | 主なリソース |
|---|---|
| 画面の配信（CDN） | `aws_cloudfront_distribution.website`、`aws_cloudfront_origin_access_control.website` |
| 画面ファイルの保存 | `aws_s3_bucket.website`（と `_policy`・`_public_access_block`・`_cors_configuration`）、`aws_s3_object.frontend`・`index_html`・`config_js` |
| 利用者の認証 | `aws_cognito_user_pool.chatbot`、`aws_cognito_user_pool_client.chatbot`、`aws_cognito_user.allowed`、`aws_api_gateway_authorizer.cognito` |
| API の入口 | `aws_api_gateway_rest_api.chatbot`、`_resource.chat`、`_method`・`_integration`（POST と OPTIONS）、`_deployment.chatbot`、`_stage.prod`、`_gateway_response.cors` |
| アプリの処理 | `aws_lambda_function.chat`、`aws_lambda_permission.api_gateway`、`aws_iam_role.chat_lambda` |
| 回答の生成（Bedrock を呼ぶ権限） | `aws_iam_role_policy.chat_lambda_bedrock`（モデル ID は Lambda の環境変数 `MODEL_ID`） |
| ログ | `aws_cloudwatch_log_group.chat_lambda`、`aws_iam_role_policy_attachment.chat_lambda_basic` |

  - **月額試算**：
    - 前提：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回。どの質問も新しい会話で、今回のログと同じくらいの長さとする（入力 6 トークン、出力 419 トークン。測った中で最も長い回の値を使った）。
    - 単価（Nova Lite、オンデマンド）：入力 0.06 ドル / 100 万トークン、出力 0.24 ドル / 100 万トークン。
    - 推論の月額 = 20,000 ×（6 × 0.06 ＋ 419 × 0.24）÷ 1,000,000 ≒ 0.0072 ＋ 2.01 ≒ **約 2.0 ドル / 月**（1 ドル 150 円で約 300 円）。
    - 出力が料金のほぼすべて（99% 以上）を占める。実装の変更（回答を 3 文以内にする）後の値（入力 36、出力 75）では、20,000 ×（36 × 0.06 ＋ 75 × 0.24）÷ 1,000,000 ≒ 約 0.40 ドル / 月 になり、約 5 分の 1 に下がる。
    - 注意：会話を続けると、それまでの会話も毎回入力に含まれる（ログでは 2 往復目で入力 431）。1 回の会話が長いほど、入力の料金が増える。
    - そのほかのサービス：Lambda（リクエスト数と実行時間 × メモリ）、API Gateway（リクエスト数）、CloudFront（転送量・リクエスト数）、S3（保存量・リクエスト数）、CloudWatch Logs（取り込み量・保存量。今は回答の全文をログに書いているので、利用が増えるとここも増える）、Cognito（月間アクティブユーザー数）にも料金がかかる。この規模では、どれも推論と同じか、それより小さい額の見込みだが、無料利用枠を引く前の正確な額は、各サービスの料金ページで確かめる必要がある。
- AI ツールを使った箇所と、自分で確かめた範囲：
  - AI ツール（Claude Code）を使った箇所：AWS へのログインのコマンドの実行（デバイスコードの許可は自分で行った）、state 用バケットの作成、画面のビルド、`terraform.tfvars` の作成、`terraform init`・`fmt`・`validate`・`plan`・`apply`（保存した plan ファイルだけを渡す）、ログイン前の `curl`、Lambda のログの取得と整理、`git restore` と差分の表示、`answer.md` への記入、commit と push。
  - 自分で確かめた範囲：`apply` の前に、毎回 AI が見せたマスク付きの plan を読んで「承認」と書いた（初回・実装・戻すときの 3 回。`-auto-approve` は使わせず、`destroy`・`state` のコマンドも使わせていない）。画面へのログインとパスワードの変更、「LoRAとは何ですか？」の質問は、自分でブラウザで行った。`answer.md` の文章の下書き（基礎の記録の表と月額試算、気づき・疑問）にも AI ツールを使い、数値はログと plan の値と照らし合わせて確かめた。比べる値は、コールドスタートでない回、かつ会話をクリアして送った回（`inputTokens` が 6 または 36）を AI がログから選び、その条件を自分も確認した。
- 気づき・疑問：
  - 料金のほとんどは出力トークンで決まるので、モデルを変えなくても、回答の長さの指示（システムプロンプト）だけで推論の費用と応答時間を大きく減らせた（出力 約 6 分の 1、応答時間 約 2.6 分の 1）。ただし回答の中身も薄くなるので、短さと分かりやすさのどちらを優先するかは、使う人や目的で決める必要がある。
  - plan を読むと、「コードを変えた」ことが `source_code_hash` の変化として表れ、ほかのリソースに影響がないことを適用前に確かめられた。戻すときも同じ値（`97za2F…`）に戻ったことで、確かに元に戻ったと判断できた。
  - 応答時間を比べるときは、コールドスタートの回と、会話の履歴が入力に含まれる回を除く必要があった。条件をそろえないと、変更の効果を正しく比べられない。
  - 疑問：今の Lambda は、回答の全文をログに書いている。利用者が増えたときに、ログの料金や、利用者の質問の内容がログに残ることを、どのように扱うべきか。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：
  - 変更したところ：`simplechat/lambda/index.py` の `request_payload` に、システムプロンプト（`"system"`）を 1 つ加えました。内容は「日本語で、要点を 3 文以内で簡潔に答える」です。`maxTokens`・`temperature` など、ほかの生成の設定は変えていません。
  - 理由：Nova Lite は、短い質問にも長い回答を返しがちです。料金は出力トークン数に比例し、応答時間も出力の長さでほぼ決まります。そこで、回答を短くすることで、1 回あたりの出力トークン（＝推論の料金）と応答時間を減らせるかを確かめます。`maxTokens` を下げる方法もありますが、それでは回答が途中で切れてしまいます（`stopReason` が `max_tokens` になる）。システムプロンプトなら、短くても文として完結した回答にできます。
  - Bedrock の Nova の `invoke_model` の形式では、システムプロンプトは `messages` とは別の `system` フィールド（`[{"text": ...}]`）で渡します。会話の履歴（`conversationHistory`）や画面とのやりとりの形は変わりません。
  - デプロイ前の確認：Bedrock の呼び出しを偽物に差し替えて `lambda_handler` を手元で実行し、送られるペイロードに `system` が入ること、`messages` の並び（user → assistant → user）と `inferenceConfig` が変わっていないこと、200 が返ることを確かめました。
- plan の差分（最後の行と、変わるリソース）：
  - 予想：`Plan: 0 to add, 1 to change, 0 to destroy.`。変わるのは `aws_lambda_function.chat` の `source_code_hash` だけ（update in-place）で、環境変数・IAM・API Gateway・CloudFront は変わらないはずです。
  - 実際の結果：予想どおり `Plan: 0 to add, 1 to change, 0 to destroy.` で、`aws_lambda_function.chat` の update in-place だけでした。値が変わるのは `source_code_hash` で、`last_modified` はコードの更新に伴って変わる時刻のため `(known after apply)` と表示されます。環境変数・IAM・API Gateway・CloudFront は変わりません。適用の結果は `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` でした。`terraform show -no-color day7.tfplan | sed ...` の結果：

```text
Terraform used the selected providers to generate the following execution
plan. Resource actions are indicated with the following symbols:
  ~ update in-place

Terraform will perform the following actions:

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-07T05:07:43.159+0000" -> (known after apply)
      ~ source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM=" -> "ZW3lGJ/zqNZ9MqlNLSbZtCa5pdXoymahdaGBkswo03w="
        tags                           = {}
        # (30 unchanged attributes hidden)

        # (4 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.
```

- 変更の前後の結果（同じ質問での違い）：
  - 比べ方：変更の前後で、画面から同じ質問（新しい会話で「LoRAとは何ですか？」）を送り、Lambda のログの `Bedrock response:` の行の `usage`（`inputTokens`・`outputTokens`）と `stopReason`、`REPORT` の行の `Duration` を比べます。
  - 予想：システムプロンプトの分だけ `inputTokens` が 30〜40 程度増え、`outputTokens` と `Duration` は減ります。料金は出力の単価のほうが高いので、出力が減れば 1 回あたりの料金も下がるはずです。

| | 変更前 | 変更後 |
|---|---|---|
| `inputTokens` | 6 | 36 |
| `outputTokens` | 419 | 66 |
| `stopReason` | `end_turn` | `end_turn` |
| `Duration`（コールドスタートの行は除く） | 1788.63 ms（新しい会話で続けて送った、コールドスタートでない回の値。この回の `outputTokens` は 346、`stopReason` は `end_turn`。コールドスタートの回は 7532.92 ms・8434.55 ms） | 676.44 ms（会話をクリアして続けて送った 2 回目の値。すぐ前の 1 回目も 663.67 ms・`outputTokens` 75。デプロイ直後のコールドスタートの回は 6139.50 ms・`outputTokens` 74） |
| 回答の様子 | 見出し（主な特徴・応用例・利点）と箇条書きを使った長い回答。途中で切れずに終わった | 見出しも箇条書きもない 3 文だけの回答（「LoRAとは、機械学習モデルの効率的な調整を可能にする技術です。」から始まる）。途中で切れずに終わった（`end_turn`） |

  - 結果のまとめ：予想どおり、`inputTokens` はシステムプロンプトの分だけ 30 増え（6 → 36）、`outputTokens` は約 6 分の 1（419 → 66。変更前は回によって 346〜419、変更後は 66〜75）、コールドスタートでない回の `Duration` は約 2.6 分の 1（1788.63 ms → 676.44 ms）に減りました。`stopReason` はどちらも `end_turn` で、短くても文は途中で切れていません。ただし、回答は「何の略か・何をする技術か・何に役立つか」だけになり、低ランク行列で重みの差分を表すという仕組みの説明は、変更前より薄くなりました。
  - 測定の注意：コールドスタートの回（`Init Duration` が付く行）は、自分のアカウントの Bedrock で `ThrottlingException` が返ったあとに共有の Bedrock へ切り替える往復も含むため、6〜8 秒かかりました。比べるときは除いています。また、会話をクリアせずに続けて送ると、前の会話が入力に含まれて `inputTokens` が増える（変更前は 6 → 431・362、変更後は 36 → 120）ので、その回も比べる対象から外しました。
- 戻し方と、戻した結果：
  - 戻し方：リポジトリ直下で `git diff simplechat/lambda/index.py` で変更点を確かめ、`git restore simplechat/lambda/index.py` で戻します（コミット後なら `git restore --source=lec07-start simplechat/lambda/index.py`）。そのあと `simplechat/terraform` で `terraform plan -out=day7.tfplan` を実行し、ふたたび `aws_lambda_function.chat` の `source_code_hash` だけが変わる（`0 to add, 1 to change, 0 to destroy`）ことを確かめてから `terraform apply day7.tfplan` で適用します。`terraform.tfvars` は変えていないので、戻す必要はありません。
  - 戻した結果：手元に `lec07-start` タグがなかったので、`git fetch -f https://github.com/matsuolab/lecture-ai-engineering-2026.git tag lec07-start` で取ってから `git restore --source=lec07-start simplechat/lambda/index.py` で戻しました（差分は `"system"` の 3 行が消えるだけ）。plan は `Plan: 0 to add, 1 to change, 0 to destroy.` で、`aws_lambda_function.chat` の `source_code_hash` が `ZW3lGJ…` → `97za2F…`（演習で最初にデプロイしたときと同じ値）に戻るだけでした。適用の結果は `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` です。同じ質問（会話をクリアして続けて 2 回）では、`inputTokens` が 36 → 6 に戻り、`outputTokens` は 345・319、`stopReason` は `end_turn`、コールドスタートでない回の `Duration` は 1704.72 ms でした。回答も、複数の段落と番号付きの箇条書き（利点 3 つ）を使った長い形に戻りました。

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

- 片付けの状況：済
- `terraform destroy` の最後の行：`Destroy complete! Resources: 36 destroyed.`
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：`バケット simplechat-tfstate-<ACCOUNT_ID>-us-east-1 を削除しました。`
