PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS monsters (
 monster_no INTEGER PRIMARY KEY, name TEXT NOT NULL, attr TEXT NOT NULL DEFAULT '闇',
 sub_attr TEXT, types TEXT NOT NULL DEFAULT '未知', rarity INTEGER, hp INTEGER, atk INTEGER, rcv INTEGER,
 skill_name TEXT, skill_text TEXT, skill_turn INTEGER, leader_skill_name TEXT, leader_skill_text TEXT,
 awakenings_json TEXT NOT NULL DEFAULT '[]', super_awakenings_json TEXT NOT NULL DEFAULT '[]',
 evolution_group_id TEXT, evolution_type TEXT, image_url TEXT, source_url TEXT, updated_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_monsters_name ON monsters(name);
CREATE INDEX IF NOT EXISTS idx_monsters_evolution ON monsters(evolution_group_id);
