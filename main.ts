// news-image-20261129 — "The Daily World Record"
//
// Sums up the world news of Sunday 29 November 2026 in one image.
// The image (entry.png, 1024x1024 JPEG) is a broadsheet-style front page
// drawn with Python + PIL: the Myanmar airstrikes lead, Spain's snap
// election, the Afghan school blast, the Ukraine drone war, record Black
// Friday sales, and a briefs strip — all from the day's reporting.
//
// This program just copies the bundled image to the output directory.
// It uses only the Node standard library and is fully deterministic:
// both runs write byte-identical files.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const srcSize = statSync(source).size;
const dstSize = statSync(target).size;
if (srcSize !== dstSize) {
  throw new Error(`size mismatch: source ${srcSize} vs output ${dstSize}`);
}
console.log(`wrote ${target} (${dstSize} bytes)`);
