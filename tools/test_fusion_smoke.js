#!/usr/bin/env node
const fs = require("node:fs");
const vm = require("node:vm");

const html = fs.readFileSync("index.html", "utf8");
const match = html.match(/<script>([\s\S]*?)<\/script>/);
if (!match) throw new Error("Application script was not found");

const elements = new Map();
function element(id) {
  if (!elements.has(id)) {
    const classes = new Set();
    elements.set(id, {
      id, value: "", textContent: "", innerHTML: "", className: "",
      style: {}, focus() {}, scrollIntoView() {},
      classList: {
        add: (...names) => names.forEach(n => classes.add(n)),
        remove: (...names) => names.forEach(n => classes.delete(n)),
        contains: name => classes.has(name)
      }
    });
  }
  return elements.get(id);
}

const storage = new Map([["pad-fusion-image-overrides-v1", JSON.stringify({"name:鹿目まどか":"data:image/jpeg;base64,dGVzdA=="})]]);
const context = {
  console,
  Date, Math, Map, Set, JSON, String, Number, Array, Object, RegExp,
  alert: message => { throw new Error("Unexpected alert: " + message); },
  setTimeout: () => 0,
  localStorage: { getItem: key => storage.get(key) || null, setItem: (key, value) => storage.set(key, value) },
  window: {},
  document: {
    getElementById: element,
    addEventListener() {},
    createElement: () => ({ click() {}, style: {} })
  },
  fetch: async () => ({
    ok: true,
    json: async () => ({ format: "pad-fusion-padmdb-catalog-v1", count: 0, characters: [] })
  })
};
context.window = context;
vm.runInNewContext(match[1], context, { timeout: 5000 });

const importedImage = context.normalizeCharacter({ name: "画像テスト", imageUrl: "data:image/jpeg;base64,dGVzdA==" });
if (!importedImage || importedImage.imageUrl !== "data:image/jpeg;base64,dGVzdA==") throw new Error("Local image data URL was not accepted during import");

context.openPicker(1);
context.choose("鹿目まどか");
if (!element("orb1").innerHTML.includes("data:image/jpeg;base64")) throw new Error("Saved character image was not restored");
context.openPicker(2);
context.choose("暁美ほむら");
context.fuse();

const result = element("result");
if (!result.classList.contains("show")) throw new Error("Fusion result did not become visible");
if (!element("resultName").textContent) throw new Error("Fusion result name is empty");
if (!element("skillText").textContent) throw new Error("Generated active skill is empty");
if (!element("leaderText").textContent) throw new Error("Generated leader skill is empty");
if (!element("awakenings").innerHTML) throw new Error("Generated awakenings are empty");
if (!element("art").innerHTML.includes("data:image/jpeg;base64")) throw new Error("Source character image was not used in fusion artwork");
console.log("Fusion smoke test passed: selection, saved image restore, fusion artwork, stats, skills, leader skill and awakenings.");
