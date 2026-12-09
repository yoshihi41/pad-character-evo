# PADデータベース構築メモ

## 方針
- 公開アプリはGitHub Pages上の静的HTML + JSONで動作します。
- SQLiteはデータ整備用のローカルDBとして使用できます。公開サイトでSQLiteサーバーは動かしません。
- Googleスプレッドシートを使う場合はUTF-8 CSVで書き出し、同じ変換スクリプトでJSON化できます。
- 画像は原則として画像URLを記録します。GitHubへ画像をコピーする場合は再配布が許可された画像だけを対象にします。

## PADMDBについて
[みんなで作るパズドラモンスターデータベース](https://padmdb.rainbowsite.net/monster) は、サイト説明で作成されたJSONデータを自由に使用できる形で公開する試みと説明されており、検索で確認できる登録数は14,378種類です（確認時点）。
個別ページにはモンスター番号、名前、レア度、タイプ、HP/攻撃/回復、スキル、リーダースキル、進化系統に加えて画像が表示されています。アプリの各キャラクターには個別ページへのリンクを設定し、元画像を確認できるようにします。

PADMDBの公開JSONをGitHub Actionsで取得し、14,000体以上のカタログに変換しています。JSON自体には画像URLが含まれていないため、画像URLを推測して設定することはしません。各モンスターの詳細ページURLをデータに持たせ、画像はPADMDBのページで確認できるようにしています。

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

画像URLは画像管理者の利用条件と再利用許可を確認してから登録してください。PADMDBの詳細ページに表示される画像も、PADMDBまたは画像管理者の利用条件が確認できるまでは、アプリ内への直接埋め込みやGitHubへのコピーを行いません。
