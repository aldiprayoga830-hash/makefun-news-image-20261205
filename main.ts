// News-image entry (Node 22, standard library only): copies the poster
// drawn by make_image.py (entry.png, next to this file) to
// /output/entry.png. The gate takes a whole PNG or JPEG of at most
// 1 MiB and 1024x1024 px; this program copies either way, but prints a
// warning on stderr when the picture is past a limit, so a local run
// shows it before you submit.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const src = new URL('./entry.png', import.meta.url);
const dest = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(src, dest);

// Local gate check on the picture itself: byte size from the file,
// pixel size from the PNG's IHDR chunk (bytes 16-23, big-endian).
const bytes = readFileSync(src);
const fileSize = statSync(src).size;
const warnings = [];
if (fileSize > MAX_BYTES) {
  warnings.push(`entry.png is ${fileSize} bytes (max ${MAX_BYTES})`);
}
const isPng = PNG_MAGIC.every((v, i) => bytes[i] === v);
if (!isPng) {
  warnings.push('entry.png is not a PNG (bad signature)');
} else {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    warnings.push(`entry.png is ${width}x${height} px (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
}
for (const w of warnings) console.error(`gate: ${w}`);
