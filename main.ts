// The front page was already rendered by render.py and saved as entry.png.
// This program only copies it to the scorer's output directory.
// No rendering happens here, so this also works when the repo directory is read-only.
import { copyFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = join(here, "entry.png");
const target = join(outDir, "entry.png");
copyFileSync(source, target);
