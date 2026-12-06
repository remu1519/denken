// content/assets の PNG を WebP に変換して public/assets に置き、寸法を src/generated/images.json に書く。
// 変換済みで元より新しいファイルは飛ばす。
import { copyFile, mkdir, readdir, stat, writeFile, rm } from 'node:fs/promises';
import path from 'node:path';
import sharp from 'sharp';

import { fileURLToPath } from 'node:url';

// パスは実行した場所ではなく site/ を基準にする
const siteDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const contentDir = path.resolve(siteDir, process.env.CONTENT_DIR ?? '../content');
const srcDir = path.join(contentDir, 'assets');
const outDir = path.join(siteDir, 'public/assets');
const manifestPath = path.join(siteDir, 'src/generated/images.json');

await mkdir(outDir, { recursive: true });
await mkdir(path.dirname(manifestPath), { recursive: true });

let files = [];
try {
  files = (await readdir(srcDir)).filter((f) => /\.(png|jpe?g)$/i.test(f));
} catch {
  // assets がまだない
}

const manifest = {};
const keep = new Set();
let converted = 0;
for (const f of files) {
  const name = f.replace(/\.[^.]+$/, '');
  const src = path.join(srcDir, f);
  const out = path.join(outDir, `${name}.webp`);
  keep.add(`${name}.webp`);
  const [s, o] = await Promise.all([stat(src), stat(out).catch(() => null)]);
  if (!o || o.mtimeMs < s.mtimeMs) {
    await sharp(src).webp({ quality: 82 }).toFile(out);
    converted++;
  }
  const meta = await sharp(out).metadata();
  manifest[`assets/${f}`] = { src: `assets/${name}.webp`, w: meta.width, h: meta.height };
}

for (const f of await readdir(outDir)) {
  if (!keep.has(f)) await rm(path.join(outDir, f));
}

// 解説とコラムの図 (SVG) はそのまま public/figures に写す
const figSrc = path.join(contentDir, 'figures');
const figOut = path.join(siteDir, 'public/figures');
await rm(figOut, { recursive: true, force: true });
await mkdir(figOut, { recursive: true });
let figs = 0;
try {
  for (const f of await readdir(figSrc)) {
    if (!f.endsWith('.svg')) continue;
    await copyFile(path.join(figSrc, f), path.join(figOut, f));
    figs++;
  }
} catch {
  // figures がまだない
}

await writeFile(manifestPath, JSON.stringify(manifest, null, 1));
console.log(`assets: ${files.length} 枚 (変換 ${converted}) / 図 ${figs} 枚 from ${contentDir}`);
