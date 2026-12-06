// news-image-20261205 entry (Node 22, standard library only).
//
// The entry image is entry.png beside this file: a one-page newspaper
// front page drawn programmatically (see draw_news.py) summing up the
// world news of Saturday 5 December 2026. This program copies it to
// /output/entry.png, after checking it against the gate limits first:
// a whole PNG, at most 1 MiB and at most 1024 by 1024 pixels.
// Anything outside the limits fails loudly (exit 1) instead of
// submitting bad bytes.
//
// Local run:  MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, 'entry.png');
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const TARGET = join(OUT_DIR, 'entry.png');

const BYTE_LIMIT = 1_048_576;
const PIXEL_LIMIT = 1024;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function abort(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

function readPngSize(buf: Buffer): { width: number; height: number } {
  if (buf.length < 24) abort('entry.png is too short to be a PNG');
  if (!buf.subarray(0, 8).equals(PNG_MAGIC)) abort('entry.png is not a PNG (bad signature)');
  if (buf.toString('ascii', 12, 16) !== 'IHDR') abort('entry.png has no IHDR chunk');
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

if (!existsSync(SOURCE)) abort(`entry.png is missing next to main.ts (${SOURCE})`);

const bytes = readFileSync(SOURCE);
if (bytes.length > BYTE_LIMIT) {
  abort(`entry.png is ${bytes.length.toLocaleString('en-US')} bytes (limit ${BYTE_LIMIT.toLocaleString('en-US')})`);
}

const { width, height } = readPngSize(bytes);
if (width < 1 || height < 1) abort(`entry.png is ${width}x${height} pixels (minimum 1x1)`);
if (width > PIXEL_LIMIT || height > PIXEL_LIMIT) {
  abort(`entry.png is ${width}x${height} pixels (limit ${PIXEL_LIMIT}x${PIXEL_LIMIT})`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);
console.log(`main.ts: copied entry.png (${bytes.length} bytes, ${width}x${height}) to ${TARGET}`);
