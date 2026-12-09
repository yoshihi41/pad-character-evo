# PAD FUSION LAB

パズドラのキャラクター2体を選択して、オリジナルモンスターを生成するファンメイドWebアプリです。

## 公開URL
https://yoshihi41.github.io/pad-character-evo/

## 特徴
- サーバー・データベース・会員登録不要
- HTML / CSS / JavaScriptのみで動作
- 2体のキャラクターを選択して合成
- スキル、リーダースキル、覚醒、超覚醒、進化形態、進化スキルを自動生成
- X投稿用テキストの生成
- 合成結果をPNG画像として保存
- スマートフォン・PC対応
- Noto Sans JP
- PADMDBの公開データからモンスター14,000体以上をデプロイ時に自動取得
- 各キャラクターからPADMDBの個別詳細ページを開き、元画像や詳細情報を確認可能
- モンスター番号、属性、タイプ、レア度、最大ステータス、スキル、リーダースキル、覚醒、超覚醒を表示
- キャラクターデータのJSON読み込み・書き出し
- 追加キャラクターをブラウザ内に保存

## キャラクターデータの追加
キャラクター選択画面の「JSONを読み込む」から、複数キャラクターをまとめて登録できます。
読み込んだデータと手入力したキャラクターは、そのブラウザのlocalStorageに保存されます。
「キャラデータを書き出す」でJSONファイルを作成できます。別の端末では、そのファイルを読み込んでデータを移行してください。

JSONは次の形式に対応します。

```json
{
  "format": "pad-fusion-characters-v1",
  "characters": [
    {
      "name": "サンプルモンスター",
      "attr": "火",
      "type": "ドラゴン",
      "icon": "🔥",
      "sub": "火 / 闇",
      "rarity": 8
    }
  ]
}
```

`characters` 配列だけのJSONファイルも読み込めます。
属性は「火」「水」「木」「光」「闇」に対応します。未指定の項目は仮の値で補完します。同じ名前のキャラクターは読み込み時に更新します。

## データの注意点
現在の初期候補はサンプルデータです。全キャラクターの最新データを自動取得する機能はまだありません。
攻略サイトの情報を利用する場合は、利用規約・著作権・再配布条件を確認し、許可された形式でデータセットを用意してください。
参考サイト：
- [パズドラ攻略Lab](https://game.technophere.com/pazudora/)
- [みんなで作るパズドラモンスターデータベース](https://padmdb.rainbowsite.net/)

## 技術構成
静的な単一HTMLアプリです。GitHub Pagesなどの静的ホスティングで公開できます。アプリ本体の実行にサーバーは必要ありません。

## 注意
本アプリは非公式のファンメイドツールです。生成されるモンスター性能はゲーム環境を参考にした創作であり、実際のゲーム内データではありません。ゲーム内キャラクター名等の権利は各権利者に帰属します。


## PADMDBデータ連携

PADMDBが公開しているJSONをGitHub Actionsで取得し、GitHub Pagesの静的ファイルとして配信します。アプリ利用者の端末からPADMDBへ直接アクセスしないため、ブラウザ側のCORS制限に依存しません。

取得対象：
- `monster_data.json`：モンスター基本情報
- `skill_list.json`：アクティブスキル
- `leader_skill_list.json`：リーダースキル
- `awaken.json`：覚醒情報
- `tags.json` / `taggings.json`：タグ情報

元データ：
https://padmdb.rainbowsite.net/listJson/

GitHub Actionsのデプロイ時に6ファイルを取得し、`tools/build_padmdb_catalog.py` がモンスター基本情報と各種ID参照を結合します。PADMDB側のデータ形式が変更された場合や配信が停止した場合は、ビルド時の検証で検知します。

PADMDBの公開JSONには画像URLが含まれていません。画像URLは推測せず、各キャラクターの詳細ページへのリンクを設定しています。PADMDBページに表示される画像をアプリへ直接埋め込む場合は、画像管理者の利用条件を確認してから実装します。

SQLiteでの管理とGoogleスプレッドシートCSVからの変換手順は [docs/DATABASE.md](docs/DATABASE.md) を参照してください。SQLiteのテーブル定義は `database/schema.sql`、JSON変換ツールは `tools/export_monsters.py` です。


## 画像の権利表記

モンスター画像や覚醒・属性アイコンを使用する場合は、ガンホーの著作物利用ガイドラインを確認し、非営利の範囲や再利用禁止などの条件に従います。サイト上にも次の権利表記を掲載しています。

© GungHo Online Entertainment Inc. All Rights Reserved.
当コンテンツの再利用（再転載・配布など）は、禁止しています。

[著作物利用ガイドライン](https://www.gungho.jp/manner/copyright.html)
