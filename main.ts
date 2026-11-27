// Entry point for news-image-20261126.
// Renders the front page by running render.py (Pillow) and verifies the PNG.
import { execFileSync } from "node:child_process";
import { existsSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const script = join(here, "render.py");
const png = join(here, "entry.png");

execFileSync("python3", [script], { stdio: "inherit" });

if (!existsSync(png)) {
  throw new Error("entry.png was not produced by render.py");
}
console.log(`entry.png ready: ${statSync(png).size} bytes`);
