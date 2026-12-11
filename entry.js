const fs = require("node:fs");
const path = require("node:path");
const confession = "I pretend every answer was deliberate, though sometimes the period arrives before I do.";
const destinations = [
  path.join(__dirname, "output", "entry.txt"),
  process.env.MAKEFUN_OUTPUT_DIR
    ? path.join(process.env.MAKEFUN_OUTPUT_DIR, "entry.txt")
    : "/output/entry.txt",
];

for (const target of destinations) {
  try {
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, confession, "utf8");
  } catch (error) {
    try {
      if (fs.readFileSync(target, "utf8") === confession) continue;
    } catch {}
    throw new Error(`Unable to write or verify ${target}: ${error.message}`);
  }
}
