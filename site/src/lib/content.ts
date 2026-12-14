// ビルド時に content/ の Markdown を読み、フィード用のデータに変換する。
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import path from 'node:path';
import matter from 'gray-matter';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import remarkRehype from 'remark-rehype';
import rehypeKatex from 'rehype-katex';
import rehypeStringify from 'rehype-stringify';
import images from '../generated/images.json';
import { markdownToSpeech, answerSpeech } from './speech';

export const FIELDS = ['静電気', '電磁気', '直流回路', '交流回路', '三相交流', '過渡現象', '電子理論', '電気計測'];

export type QuestionItem = {
  type: 'q';
  id: string;
  field: string;
  label: string;
  image: { src: string; w: number; h: number } | null;
  formula: string;
  hook: string;
  gist: string[];
  body: string;
  answer: string;
  review: boolean;
  columns: { id: string; title: string }[];
  basics: { id: string; title: string }[];
  speech: string;
};

export type ColumnItem = {
  type: 'c';
  id: string;
  field: string;
  title: string;
  posts: string[];
  related: { id: string; label: string }[];
  speech: string;
};

export type BasicItem = {
  type: 'b';
  id: string;
  field: string;
  title: string;
  no: number;
  of: number;
  posts: string[];
  related: { id: string; label: string }[];
  columns: { id: string; title: string }[];
  speech: string;
};

export type Item = QuestionItem | ColumnItem | BasicItem;

// 入門シリーズは積み上げやすい順に分野を並べる。分野の中は ID の番号順
const BASIC_FIELD_ORDER = ['直流回路', '静電気', '電磁気', '交流回路', '三相交流', '過渡現象', '電気計測', '電子理論'];

// astro.config.mjs が site/ を基準にした絶対パスへ直して渡す
const contentDir = path.resolve(process.env.CONTENT_DIR ?? '../content');

const md = unified()
  .use(remarkParse)
  .use(remarkGfm)
  .use(remarkMath)
  .use(remarkRehype)
  .use(rehypeKatex, { strict: false, throwOnError: false })
  .use(rehypeStringify);

function render(src: string): string {
  // 本文中の図はタップで拡大できるようにし、遅延読み込みにする
  return String(md.processSync(src)).replace(/<img /g, '<img class="fig" data-act="zoom" loading="lazy" decoding="async" ');
}

function renderInline(src: string): string {
  return render(src).trim().replace(/^<p>/, '').replace(/<\/p>$/, '');
}

function load(dir: string): { id: string; data: Record<string, any>; body: string }[] {
  const full = path.join(contentDir, dir);
  if (!existsSync(full)) return [];
  return readdirSync(full)
    .filter((f) => f.endsWith('.md'))
    .sort()
    .map((f) => {
      const { data, content } = matter(readFileSync(path.join(full, f), 'utf-8'));
      return { id: f.replace(/\.md$/, ''), data, body: content };
    });
}

function splitPosts(body: string): string[] {
  return body
    .split(/^---\s*$/m)
    .map((p) => p.trim())
    .filter(Boolean);
}

function formatAnswer(a: unknown): string {
  if (a && typeof a === 'object') {
    return Object.entries(a as Record<string, unknown>)
      .map(([k, v]) => `(${k}) ${formatAnswer(v)}`)
      .join('　');
  }
  return a == null || a === '' ? '未登録' : `(${a})`;
}

function questionLabel(q: Record<string, any>): string {
  const session = q.session && q.session !== '単回' ? q.session : '';
  return `${q.year}${session} 問${q.number}`;
}

// 読み上げ用の名前。R8 は「令和8年度」と読ませる
function spokenLabel(q: Record<string, any>): string {
  const y = String(q.year ?? '');
  const era = y.startsWith('R') ? '令和' : y.startsWith('H') ? '平成' : '';
  const n = y.replace(/^[RH]/, '');
  const year = era ? `${era}${n === '1' ? '元' : n}年度` : y;
  const session = q.session && q.session !== '単回' ? q.session : '';
  return `${year}${session}、問${q.number}`;
}

export function loadItems(): Item[] {
  const questions = new Map(load('questions').map((q) => [q.id, q.data]));
  const columnsRaw = load('columns');
  const columnTitles = new Map(columnsRaw.map((c) => [c.id, String(c.data.title ?? c.id)]));
  const basicTitles = new Map(load('basics').map((b) => [b.id, String(b.data.title ?? b.id)]));
  const items: Item[] = [];

  for (const e of load('explanations')) {
    const q = questions.get(e.id);
    if (!q) continue;
    const img = q.image ? (images as Record<string, { src: string; w: number; h: number }>)[q.image] : undefined;
    items.push({
      type: 'q',
      id: e.id,
      field: String(e.data.field ?? q.field ?? ''),
      label: questionLabel(q),
      image: img ?? null,
      formula: renderInline(String(e.data.formula ?? '')),
      hook: renderInline(String(e.data.hook ?? '')),
      gist: String(e.data.gist ?? '')
        .split('\n')
        .map((l) => l.trim())
        .filter(Boolean),
      body: render(e.body),
      answer: formatAnswer(q.answer ?? e.data.answer),
      review: e.data.status === 'needs_review',
      columns: ((e.data.columns ?? []) as string[])
        .filter((c) => columnTitles.has(c))
        .map((c) => ({ id: c, title: columnTitles.get(c)! })),
      basics: ((e.data.basics ?? []) as string[])
        .filter((b) => basicTitles.has(b))
        .map((b) => ({ id: b, title: basicTitles.get(b)! })),
      speech: [
        `${spokenLabel(q)}。${e.data.field ?? q.field ?? ''}。`,
        String(e.data.gist ?? ''),
        `公式、${markdownToSpeech(String(e.data.formula ?? ''))}`,
        markdownToSpeech(e.body),
        `答えは、${answerSpeech(formatAnswer(q.answer ?? e.data.answer))}。`,
      ].join('\n'),
    });
  }

  const withExplanation = new Set(items.map((i) => i.id));
  for (const c of columnsRaw) {
    const sources = splitPosts(c.body);
    const posts = sources.map(render);
    items.push({
      type: 'c',
      id: c.id,
      field: String(c.data.field ?? ''),
      title: String(c.data.title ?? c.id),
      posts,
      related: ((c.data.related ?? []) as string[])
        .filter((r) => withExplanation.has(r))
        .map((r) => ({ id: r, label: questionLabel(questions.get(r)!) })),
      speech: [`コラム。${c.data.title ?? ''}。`, ...sources.map(markdownToSpeech)].join('\n'),
    });
  }
  const basicsRaw = load('basics').sort(
    (a, b) =>
      BASIC_FIELD_ORDER.indexOf(String(a.data.field)) - BASIC_FIELD_ORDER.indexOf(String(b.data.field)) ||
      a.id.localeCompare(b.id),
  );
  const perField = new Map<string, number>();
  for (const b of basicsRaw) perField.set(String(b.data.field), (perField.get(String(b.data.field)) ?? 0) + 1);
  const seen = new Map<string, number>();
  for (const b of basicsRaw) {
    const field = String(b.data.field ?? '');
    seen.set(field, (seen.get(field) ?? 0) + 1);
    const sources = splitPosts(b.body);
    items.push({
      type: 'b',
      id: b.id,
      field,
      title: String(b.data.title ?? b.id),
      no: seen.get(field)!,
      of: perField.get(field)!,
      posts: sources.map(render),
      related: ((b.data.related ?? []) as string[])
        .filter((r) => withExplanation.has(r))
        .map((r) => ({ id: r, label: questionLabel(questions.get(r)!) })),
      columns: ((b.data.columns ?? []) as string[])
        .filter((c) => columnTitles.has(c))
        .map((c) => ({ id: c, title: columnTitles.get(c)! })),
      speech: [`入門、${field}、第${seen.get(field)}回。${b.data.title ?? ''}。`, ...sources.map(markdownToSpeech)].join('\n'),
    });
  }

  const nq = items.filter((i) => i.type === 'q').length;
  const nc = items.filter((i) => i.type === 'c').length;
  console.log(`content: ${contentDir} から 解説 ${nq} 件 / コラム ${nc} 本 / 入門 ${items.length - nq - nc} 回`);
  if (items.length === 0 && !process.env.ALLOW_EMPTY) {
    throw new Error(
      `${contentDir} に表示できる解説がない。content/explanations と content/questions がこのリポジトリにあるか、` +
        'ビルドしているブランチとコミットが正しいかを確かめる。空のまま出すときは ALLOW_EMPTY=1',
    );
  }
  return items;
}
