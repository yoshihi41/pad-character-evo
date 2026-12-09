#!/usr/bin/env python3
"""Build a compact, browser-ready catalog from PADMDB's public JSON files."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "padmdb-source"
OUTPUT = ROOT / "data" / "padmdb" / "catalog.json"

ATTRS = {1: "火", 2: "水", 3: "木", 4: "光", 5: "闇"}
TYPES = {
    1: "神", 2: "ドラゴン", 3: "悪魔", 4: "バランス",
    5: "攻撃", 6: "体力", 7: "回復", 8: "進化用",
    9: "能力覚醒用", 10: "強化合成用", 11: "売却用", 12: "マシン",
}
ORB = {"火": "🔥", "水": "💧", "木": "🌿", "光": "✨", "闇": "🌙"}

def read_json(name):
    return json.loads((SOURCE / name).read_text(encoding="utf-8"))

def lookup_name(index, value):
    if value is None:
        return ""
    row = index.get(str(value), {})
    return row.get("name", "") if isinstance(row, dict) else ""

def main():
    monsters = read_json("monster_data.json")
    skills = read_json("skill_list.json")
    leaders = read_json("leader_skill_list.json")
    awaken = read_json("awaken.json")
    tag_data = read_json("tags.json")
    taggings = read_json("taggings.json").get("monster", {})
    tags = {str(row["id"]): row.get("text", "") for row in tag_data.get("items", [])}

    output = []
    for row in monsters:
        if not isinstance(row, dict) or not row.get("name"):
            continue
        attrs = row.get("attributes") or []
        type_ids = row.get("types") or []
        param = row.get("maxParam") or {}
        skill = skills.get(str(row.get("skill")), {}) if row.get("skill") is not None else {}
        leader = leaders.get(str(row.get("leaderSkill")), {}) if row.get("leaderSkill") is not None else {}
        awaken_ids = row.get("awakens") or []
        super_ids = row.get("superAwakens") or []
        evolution = row.get("evolution") or {}
        attr = ATTRS.get(attrs[0] if len(attrs) > 0 else None, "闇")
        sub = ATTRS.get(attrs[1] if len(attrs) > 1 else None, "")
        type_names = [TYPES[x] for x in type_ids if x in TYPES]
        awaken_names = [lookup_name(awaken, x) for x in awaken_ids if x]
        super_names = [lookup_name(awaken, x) for x in super_ids if x]
        monster_tags = [tags.get(str(x), "") for x in taggings.get(str(row.get("no")), [])]
        record = {
            "name": row["name"], "monsterNo": row.get("no"),
            "attr": attr, "sub": sub or attr,
            "type": " / ".join(type_names) if type_names else "未知",
            "icon": ORB.get(attr, "❔"), "rarity": row.get("rare") or 7,
            "hp": param.get("hp") if isinstance(param, dict) else None,
            "atk": param.get("attack") if isinstance(param, dict) else None,
            "rcv": param.get("recovery") if isinstance(param, dict) else None,
            "skillName": skill.get("name", ""), "skillText": skill.get("description", ""),
            "skillTurn": skill.get("minTurn"),
            "leaderSkillName": leader.get("name", ""), "leaderSkillText": leader.get("description", ""),
            "awakenings": [x for x in awaken_names if x],
            "superAwakenings": [x for x in super_names if x],
            "evolutionGroupId": str(evolution.get("baseNo") or ""),
            "evolutionType": str(row.get("evolutionType") or ""),
            "tags": [x for x in monster_tags if x],
            "imageUrl": "", "sourceUrl": f"https://padmdb.rainbowsite.net/monster/{row.get('no')}" if row.get("no") is not None else "https://padmdb.rainbowsite.net/monster",
            "isPadmdb": True,
        }
        output.append(record)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {"format": "pad-fusion-padmdb-catalog-v1", "count": len(output), "characters": output}
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"PADMDB catalog created: {len(output):,} monsters, {OUTPUT.stat().st_size:,} bytes")

if __name__ == "__main__":
    main()
