import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig } from 'astro/config';

// content/ の場所は、ビルドを実行した場所ではなくこのファイルの位置から決める。
// CONTENT_DIR を渡すときも site/ からの相対パスで書く。
const siteDir = path.dirname(fileURLToPath(import.meta.url));
process.env.CONTENT_DIR = path.resolve(siteDir, process.env.CONTENT_DIR ?? '../content');

export default defineConfig({
  output: 'static',
  build: { format: 'file' },
  devToolbar: { enabled: false },
});
