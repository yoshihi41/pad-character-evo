#!/usr/bin/env node
const fs = require("node:fs");
const vm = require("node:vm");

const html = fs.readFileSync("index.html", "utf8");
const match = html.match(/<script>([\\s\\S]*?)<\\/script>/);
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

const context = {
  console,
  Date, Math, Map, Set, JSON, String, Number, Array, Object, RegExp,
  alert: message => { throw new Error("Unexpected alert: " + message); },
  setTimeout: () => 0,
  localStorage: { getItem: () => null, setItem: () => {} },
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

context.openPicker(1);
context.choose("鹿目まどか");
context.openPicker(2);
context.choose("暁美ほむら");
context.fuse();

const result = element("result");
if (!result.classList.contains("show")) throw new Error("Fusion result did not become visible");
if (!element("resultName").textContent) throw new Error("Fusion result name is empty");
if (!element("skillText").textContent) throw new Error("Generated active skill is empty");
if (!element("leaderText").textContent) throw new Error("Generated leader skill is empty");
if (!element("awakenings").innerHTML) throw new Error("Generated awakenings are empty");
console.log("Fusion smoke test passed: selection, fusion, stats, skills, leader skill and awakenings.");
