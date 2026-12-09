#!/usr/bin/env python3
import argparse, csv, json, sqlite3
from pathlib import Path

def parse_json(value, default):
    if value in (None, ""): return default
    try: return json.loads(value)
    except (TypeError, json.JSONDecodeError): return default

def normalize(row):
    d = dict(row)
    return {
      "monsterNo": d.get("monster_no") or d.get("monsterNo") or d.get("no"),
      "name": d.get("name") or d.get("monster_name"),
      "attr": d.get("attr") or d.get("attribute") or "闇",
      "sub": d.get("sub_attr") or d.get("sub") or d.get("subAttr") or "",
      "type": d.get("types") or d.get("type") or "未知",
      "rarity": d.get("rarity"), "hp": d.get("hp"),
      "atk": d.get("atk") or d.get("attack"), "rcv": d.get("rcv") or d.get("recovery"),
      "skillName": d.get("skill_name") or d.get("skillName") or "",
      "skillText": d.get("skill_text") or d.get("skillText") or "",
      "skillTurn": d.get("skill_turn") or d.get("skillTurn"),
      "leaderSkillName": d.get("leader_skill_name") or d.get("leaderSkillName") or "",
      "leaderSkillText": d.get("leader_skill_text") or d.get("leaderSkillText") or "",
      "awakenings": parse_json(d.get("awakenings_json") or d.get("awakenings"), []),
      "superAwakenings": parse_json(d.get("super_awakenings_json") or d.get("superAwakenings"), []),
      "evolutionGroupId": d.get("evolution_group_id") or d.get("evolutionGroupId") or "",
      "evolutionType": d.get("evolution_type") or d.get("evolutionType") or "",
      "imageUrl": d.get("image_url") or d.get("imageUrl") or "",
      "sourceUrl": d.get("source_url") or d.get("sourceUrl") or "",
      "updatedAt": d.get("updated_at") or d.get("updatedAt") or ""
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input"); p.add_argument("output")
    p.add_argument("--table",default="monsters")
    args=p.parse_args(); src=Path(args.input)
    if src.suffix.lower()==".csv":
        with src.open(encoding="utf-8-sig",newline="") as f:
            records=[normalize(r) for r in csv.DictReader(f)]
    else:
        con=sqlite3.connect(src); con.row_factory=sqlite3.Row
        try: records=[normalize(r) for r in con.execute('SELECT * FROM "'+args.table.replace('"','')+'"').fetchall()]
        finally: con.close()
    records=[r for r in records if r["name"]]
    records.sort(key=lambda r:(r["monsterNo"] is None,r["monsterNo"] or 0,r["name"]))
    out={"format":"pad-fusion-characters-v1","source":"local-sqlite-or-csv","characters":records}
    Path(args.output).write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Exported",len(records),"monsters ->",args.output)

if __name__=="__main__": main()
