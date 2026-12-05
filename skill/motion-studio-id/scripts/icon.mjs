#!/usr/bin/env node
// icon.mjs — pull an open-source SVG icon from local packs and recolor it to the brand palette.
//
//   node icon.mjs search <term>                       # list matching names across packs
//   node icon.mjs get <pack>:<name> <out.svg> [--color #214395] [--stroke 1.75] [--size 96]
//
// packs: lucide (ISC), tabler (MIT, outline), tabler-filled, simple (CC0 brand marks)
// Brand marks from `simple` are for third-party logos (WhatsApp, Instagram...). Never use them
// to stand in for the CLIENT's own logo: that always comes from the brand kit.
import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

import { homedir } from "node:os";
const NM = `${process.env.MS_HOME || homedir() + "/.local/share/motion-studio"}/node_modules`;
const PACKS = {
  lucide: join(NM, "lucide-static/icons"),
  tabler: join(NM, "@tabler/icons/icons/outline"),
  "tabler-filled": join(NM, "@tabler/icons/icons/filled"),
  simple: join(NM, "simple-icons/icons"),
};
const [cmd, a1, a2, ...rest] = process.argv.slice(2);
const opt = (k, d) => { const i = rest.indexOf("--" + k); return i < 0 ? d : rest[i + 1]; };

if (cmd === "search" && a1) {
  for (const [p, dir] of Object.entries(PACKS)) {
    const hits = readdirSync(dir).filter((f) => f.endsWith(".svg") && f.includes(a1.toLowerCase())).map((f) => f.slice(0, -4));
    if (hits.length) console.log(`${p}: ${hits.slice(0, 25).join(", ")}${hits.length > 25 ? ` (+${hits.length - 25})` : ""}`);
  }
} else if (cmd === "get" && a1 && a2) {
  const [pack, name] = a1.split(":");
  if (!PACKS[pack]) throw new Error("unknown pack " + pack);
  let svg = readFileSync(join(PACKS[pack], name + ".svg"), "utf8");
  const color = opt("color", "currentColor"), size = opt("size", null), sw = opt("stroke", null);
  svg = svg.replace(/<!--[\s\S]*?-->/g, "").trim();
  if (pack === "simple") {
    svg = svg.replace("<svg ", `<svg fill="${color}" `);
  } else {
    svg = svg.replace(/stroke="currentColor"/g, `stroke="${color}"`).replace(/fill="currentColor"/g, `fill="${color}"`);
    if (sw) svg = svg.replace(/stroke-width="[^"]*"/, `stroke-width="${sw}"`);
  }
  if (size) svg = svg.replace(/width="[^"]*"/, `width="${size}"`).replace(/height="[^"]*"/, `height="${size}"`);
  if (!svg.includes(color) && color !== "currentColor") throw new Error("recolor failed: no color attribute in " + a1);
  writeFileSync(a2, svg + "\n");
  console.log(`saved ${a2} (${pack}:${name}, ${color})`);
} else {
  console.error("usage: icon.mjs search <term> | get <pack>:<name> <out.svg> [--color #hex] [--stroke n] [--size px]");
  process.exit(2);
}
