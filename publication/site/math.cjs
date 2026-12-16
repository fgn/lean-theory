// Static MathML avoids browser-side typesetting and network dependencies.
const fs = require("node:fs");
const katex = require("katex");
const input = JSON.parse(fs.readFileSync(0, "utf8"));
let failures = [];
let output = input.map(([source, display]) => {
  try {
    let html = katex.renderToString(source, {
      output: "mathml", throwOnError: true, trust: false,
      displayMode: display, strict: "ignore", maxExpand: 1000
    });
    return html.replace(/^<span class="katex">/, "").replace(/<\/span>$/, "");
  } catch (e) {
    failures.push([source, e.message]);
    return null;
  }
});
process.stdout.write(JSON.stringify({ output, failures }));
