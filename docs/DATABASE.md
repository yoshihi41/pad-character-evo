# PADデータベース構築メモ

## 方針
- 公開アプリはGitHub Pages上の静的HTML + JSONで動作します。
- SQLiteはデータ整備用のローカルDBとして使用できます。公開サイトでSQLiteサーバーは動かしません。
- Googleスプレッドシートを使う場合はUTF-8 CSVで書き出し、同じ変換スクリプトでJSON化できます。
- 画像は原則として画像URLを記録します。GitHubへ画像をコピーする場合は再配布が許可された画像だけを対象にします。

## PADMDBについて
[みんなで作るパズドラモンスターデータベース](https://padmdb.rainbowsite.net/monster) は、サイト説明で作成されたJSONデータを自由に使用できる形で公開する試みと説明されており、検索で確認できる登録数は14,378種類です（確認時点）。
個別ページにはモンスター番号、名前、レア度、タイプ、HP/攻撃/回復、スキル、リーダースキル、進化系統などが掲載されています。

ただし、現時点で一覧・個別ページから機械取得用JSONの正確なダウンロードURL/API仕様を確認できていません。非公開APIやURLを推測して接続することは避けています。公開JSONの配布先が確認できたら、少数件で項目と画像URLを検証し、その後に全件変換します。

## SQLiteの作成
Python 3があるPCで実行します。

~~~bash
sqlite3 pad-monsters.sqlite < database/schema.sql
~~~

モンスター番号を主キーとして進化形態ごとに1行を登録します。evolution_group_idで同じ進化系統を関連付けます。

## JSONへの変換
SQLite:
~~~bash
python tools/export_monsters.py pad-monsters.sqlite data/characters.json
~~~

CSV（GoogleスプレッドシートからUTF-8 CSVでダウンロード）:
~~~bash
python tools/export_monsters.py monsters.csv data/characters.json
~~~

生成したJSONはアプリのキャラクター選択画面にある「JSONを読み込む」から取り込めます。

## 主な項目
monsterNo, name, attr, sub, type, rarity, hp, atk, rcv, skillName, skillText, skillTurn, leaderSkillName, leaderSkillText, awakenings, superAwakenings, evolutionGroupId, evolutionType, imageUrl, sourceUrl, updatedAt

画像URLは外部サイトの利用条件とリンク可否を確認してから登録してください。外部画像URLは配信元の変更やアクセス制限で表示されなくなる可能性があります。
