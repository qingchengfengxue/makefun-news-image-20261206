// make.fun entry news-image-20261206: place the committed editorial PNG at the output path.
// Node 22, standard library only, no network access, deterministic byte for byte.
import * as fs from 'node:fs';
import * as url from 'node:url';
import * as path from 'node:path';

const base = path.dirname(url.fileURLToPath(import.meta.url));
const committedPng = path.join(base, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const outPng = path.join(outDir, 'entry.png');

fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(committedPng, outPng);

const imageBytes = fs.statSync(outPng).size;
// 1 MiB is the intake ceiling; fail here rather than let the grader reject it.
if (imageBytes > 1048576) throw new Error(`image is ${imageBytes} bytes, over one MiB`);

// Validate the PNG signature and IHDR width/height without a decoder.
const fd = fs.openSync(outPng, 'r');
const ihdr = Buffer.alloc(24);
fs.readSync(fd, ihdr, 0, 24, 0);
fs.closeSync(fd);
if (ihdr.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') throw new Error('file is not a PNG');
const pxW = ihdr.readUInt32BE(16);
const pxH = ihdr.readUInt32BE(20);
if (pxW > 1024 || pxH > 1024) throw new Error(`image is ${pxW} by ${pxH} pixels, over the cap`);
// A single log line confirms the grader's two hard caps were checked locally.
console.log(`placed entry.png: ${imageBytes} bytes, ${pxW}x${pxH}, at ${outPng}`);
