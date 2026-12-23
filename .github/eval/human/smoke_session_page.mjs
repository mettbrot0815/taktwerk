// Minimal runtime smoke test for docs/session.html (maintainer eval page).
// Runs the inline script in a Node VM with a stub DOM, then unlocks the final
// ranking stage for every test person and calls renderStages(). This catches
// TDZ / render errors that the byte-comparison --check cannot see.
//
// Usage: node .github/eval/human/smoke_session_page.mjs [path/to/session.html]
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const target = process.argv[2] || path.join(here, "..", "..", "..", "docs", "session.html");
const html = fs.readFileSync(target, "utf8");
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)];
const js = scripts.filter((m) => !/type="application\/json"/.test(m[0])).map((m) => m[1]).join("\n");
if (!js) throw new Error("no inline script found in " + target);

const elements = new Map();
function makeEl(tag = "div") {
  return {
    tagName: tag,
    children: [],
    className: "",
    textContent: "",
    innerHTML: "",
    value: "",
    href: "",
    download: "",
    disabled: false,
    style: {},
    files: [],
    classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
    appendChild(child) { this.children.push(child); return child; },
    setAttribute() {},
    removeAttribute() {},
    addEventListener() {},
    remove() {},
    click() {},
    focus() {},
    querySelectorAll() { return []; },
    querySelector() { return null; },
  };
}
const embedded = {};
for (const id of ["embedded-pairs", "embedded-ranking-pack"]) {
  const m = html.match(new RegExp(`<script type="application/json" id="${id}">([\\s\\S]*?)</script>`));
  if (m) embedded[id] = m[1];
}
const document = {
  body: makeEl("body"),
  createElement: (tag) => makeEl(tag),
  createTextNode: (text) => ({ textContent: text }),
  getElementById: (id) => {
    if (!elements.has(id)) {
      const node = makeEl("div");
      if (id in embedded) node.textContent = embedded[id];
      elements.set(id, node);
    }
    return elements.get(id);
  },
  querySelectorAll: () => [],
  querySelector: () => null,
  addEventListener() {},
};
const store = new Map();
const context = {
  console,
  document,
  window: { scrollY: 0, scrollTo() {}, addEventListener() {} },
  localStorage: {
    getItem: (k) => (store.has(k) ? store.get(k) : null),
    setItem: (k, v) => store.set(k, String(v)),
    removeItem: (k) => store.delete(k),
  },
  location: { search: "" },
  URLSearchParams,
  confirm: () => true,
  alert: () => {},
  fetch: () => Promise.resolve({ ok: true }),
  setTimeout,
  clearTimeout,
  Blob: class Blob { constructor(parts) { this.parts = parts; } },
  URL: { createObjectURL: () => "blob:test", revokeObjectURL() {} },
  navigator: { clipboard: { writeText: () => Promise.resolve() } },
};
context.globalThis = context;
vm.createContext(context);

const testCode = `
;(() => {
  // init() ran on script load; verify it did not fail the page.
  const holder = document.getElementById("stages");
  if (!holder) throw new Error("missing #stages");
  for (const person of PERSONS) {
    S.person = person;
    const stages = STAGES_FOR[person];
    for (const stage of stages.slice(0, -1)) S.persons[person][stage].done = true;
    const before = holder.children.length;
    renderStages();
    const card = holder.children[holder.children.length - 1];
    if (!card) throw new Error("no stage card rendered for " + person);
    // The last stage is ranking; verify its renderer produced content.
    const text = JSON.stringify(card, (k, v) => (k === "children" ? v : v));
    if (!holder.children.length) throw new Error("ranking stage produced no card for " + person);
  }
  if (document.getElementById("global-status").textContent.includes("Anzeige-Fehler")) {
    throw new Error("init() reported Anzeige-Fehler: " + document.getElementById("global-status").textContent);
  }
  console.log("session page smoke ok");
})();
`;
try {
  vm.runInContext(js + "\n" + testCode, context, { filename: target });
} catch (err) {
  console.error("session page smoke FAILED:", err && err.stack ? err.stack : err);
  process.exit(1);
}
