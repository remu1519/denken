// フィードの描画と、既読・お気に入り・絞り込み・詳細表示。
// データはビルド時に埋め込んだ JSON。通信は画像の読み込みだけ。
import { initPlayer, start as startSpeech, stop as stopSpeech, isCurrent, toggle as toggleSpeech, speechSupported } from './player';

type QuestionItem = {
  type: 'q'; id: string; field: string; label: string;
  image: { src: string; w: number; h: number } | null;
  formula: string; hook: string; gist: string[]; body: string; answer: string; review: boolean;
  columns: { id: string; title: string }[];
  basics: { id: string; title: string }[];
  speech: string;
};
type ColumnItem = {
  type: 'c'; id: string; field: string; title: string; posts: string[];
  related: { id: string; label: string }[];
  speech: string;
};
type BasicItem = {
  type: 'b'; id: string; field: string; title: string; no: number; of: number; posts: string[];
  related: { id: string; label: string }[]; columns: { id: string; title: string }[];
  speech: string;
};
type Item = QuestionItem | ColumnItem | BasicItem;

const BATCH = 12;
const READ_DELAY_MS = 1500;
const COLUMN_PREVIEW = 2;

const items: Item[] = JSON.parse(document.getElementById('feed-data')!.textContent || '[]');
const byId = new Map(items.map((i) => [i.id, i]));

const $feed = document.getElementById('feed')!;
const $sentinel = document.getElementById('sentinel')!;
const $end = document.getElementById('end')!;
const $count = document.getElementById('count')!;
const $sheet = document.getElementById('sheet')!;
const $sheetBody = document.getElementById('sheet-body')!;
const $lightbox = document.getElementById('lightbox')!;
const $lbScroll = document.getElementById('lb-scroll')!;
const $lbImg = document.getElementById('lb-img') as HTMLImageElement;
const $endText = document.getElementById('end-text')!;

// ---------------------------------------------------------------- 保存

function loadSet(key: string): Set<string> {
  try {
    return new Set(JSON.parse(localStorage.getItem(key) || '[]'));
  } catch {
    return new Set();
  }
}
function saveSet(key: string, s: Set<string>) {
  localStorage.setItem(key, JSON.stringify([...s]));
}
const read = loadSet('denken.read');
const fav = loadSet('denken.fav');
// わかった問題。フィードの最後に回し、設定で隠せる
const known = loadSet('denken.known');
let hideKnown = localStorage.getItem('denken.hideKnown') === '1';

function markRead(id: string) {
  if (read.has(id)) return;
  read.add(id);
  saveSet('denken.read', read);
  document.querySelectorAll(`[data-id="${CSS.escape(id)}"]`).forEach((el) => el.classList.add('is-read'));
  updateCount();
}

function toggleFav(id: string) {
  if (fav.has(id)) fav.delete(id);
  else fav.add(id);
  saveSet('denken.fav', fav);
  document.querySelectorAll<HTMLButtonElement>(`[data-id="${CSS.escape(id)}"] [data-act="fav"]`).forEach((b) => {
    b.setAttribute('aria-pressed', String(fav.has(id)));
    b.textContent = fav.has(id) ? '★' : '☆';
  });
}

// ---------------------------------------------------------------- 並び

let type: 'all' | 'q' | 'c' | 'b' = 'all';
let filter = 'all';
let order: Item[] = [];
let cursor = 0;

function shuffle<T>(a: T[]): T[] {
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function toggleKnown(id: string) {
  if (known.has(id)) known.delete(id);
  else known.add(id);
  saveSet('denken.known', known);
  if (known.has(id)) markRead(id);
  document.querySelectorAll<HTMLElement>(`[data-id="${CSS.escape(id)}"]`).forEach((el) => {
    el.classList.toggle('is-known', known.has(id));
    el.querySelector('[data-act="known"]')?.setAttribute('aria-pressed', String(known.has(id)));
  });
  updateCount();
}

function setHideKnown(on: boolean) {
  hideKnown = on;
  localStorage.setItem('denken.hideKnown', on ? '1' : '0');
  document.querySelectorAll('[data-setting="hide-known"]').forEach((b) => b.setAttribute('aria-pressed', String(on)));
}

function matches(i: Item): boolean {
  // 入門は順番に読むものなので、「すべて」のランダムな流れには混ぜない
  if (type === 'all' ? i.type === 'b' : i.type !== type) return false;
  // 「わかった」の一覧を見ているときは、隠す設定に関係なく出す
  if (filter === 'known') return known.has(i.id);
  if (hideKnown && known.has(i.id)) return false;
  if (filter === 'all') return true;
  if (filter === 'fav') return fav.has(i.id);
  return i.field === filter;
}

function rebuild() {
  stopSpeech();
  const pool = items.filter(matches);
  const fresh = pool.filter((i) => !known.has(i.id));
  // 入門は目次の順のまま。わかった回だけ最後に回す
  if (type === 'b') order = [...fresh, ...pool.filter((i) => known.has(i.id))];
  else order = [
    ...shuffle(fresh.filter((i) => !read.has(i.id))),
    ...shuffle(fresh.filter((i) => read.has(i.id))),
    ...shuffle(pool.filter((i) => known.has(i.id))),
  ];
  cursor = 0;
  $feed.replaceChildren();
  $end.hidden = true;
  updateCount();
  more();
  if (type === 'b') resumeBasics();
}

// 入門を開いたら、まだ読んでいない最初の回までそのまま進める
function resumeBasics() {
  const i = order.findIndex((x) => !read.has(x.id));
  if (i <= 0) return;
  while (i >= cursor && cursor < order.length) more();
  requestAnimationFrame(() =>
    $feed.querySelector<HTMLElement>(`[data-id="${CSS.escape(order[i].id)}"]`)?.scrollIntoView({ block: 'start' }),
  );
}

function more() {
  const frag = document.createDocumentFragment();
  for (const item of order.slice(cursor, cursor + BATCH)) {
    const el = cardElement(item, false);
    frag.append(el);
    readObserver.observe(el);
  }
  cursor = Math.min(cursor + BATCH, order.length);
  $feed.append(frag);
  $end.hidden = cursor < order.length;
  $endText.textContent = order.length ? 'ひととおり読みました' : '該当するものがありません';
}

function updateCount() {
  const pool = items.filter(matches);
  const unread = pool.filter((i) => !read.has(i.id) && !known.has(i.id)).length;
  $count.textContent = `未読 ${unread} / ${pool.length}`;
}

// ---------------------------------------------------------------- カード

const CHECK =
  '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const SPEAKER =
  '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>';

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

function cardElement(item: Item, expanded: boolean): HTMLElement {
  const el = document.createElement('article');
  el.className = `card card-${item.type}${read.has(item.id) ? ' is-read' : ''}${expanded ? ' is-open' : ''}${isCurrent(item.id) ? ' is-speaking' : ''}${known.has(item.id) ? ' is-known' : ''}`;
  el.dataset.id = item.id;
  el.innerHTML = item.type === 'q' ? questionHtml(item) : item.type === 'b' ? basicHtml(item, expanded) : columnHtml(item);
  return el;
}

function actions(item: Item, primary: string): string {
  const on = fav.has(item.id);
  const speak = speechSupported
    ? `<button class="btn-icon speak" data-act="speak" aria-label="読み上げ">${SPEAKER}</button>`
    : '';
  return `<footer class="actions">${primary}<span class="act-icons"><button class="btn-icon known" data-act="known" aria-pressed="${known.has(item.id)}" aria-label="わかった">${CHECK}</button>${speak}<button class="btn-icon fav" data-act="fav" aria-pressed="${on}" aria-label="お気に入り">${on ? '★' : '☆'}</button></span></footer>`;
}

function questionHtml(q: QuestionItem): string {
  const img = q.image
    ? `<img class="qimg" data-act="zoom" src="${esc(q.image.src)}" width="${q.image.w}" height="${q.image.h}" loading="lazy" decoding="async" alt="${esc(q.label)} の問題">`
    : '';
  const pre = q.basics.length
    ? `<p class="links">前提の入門 ${q.basics.map((b) => `<a href="#/b/${esc(b.id)}">${esc(b.title)}</a>`).join(' ')}</p>`
    : '';
  const cols = q.columns.length
    ? `<p class="links">関連コラム ${q.columns.map((c) => `<a href="#/c/${esc(c.id)}">${esc(c.title)}</a>`).join(' ')}</p>`
    : '';
  // ざっくりがあれば、閉じた状態ではそれを見せ、公式と着眼点は開いてから出す
  const head = `<p class="formula"><span class="lbl">公式</span>${q.formula}</p><p class="hook"><span class="lbl">着眼点</span>${q.hook}</p>`;
  const gist = `<p class="gist">${q.gist.map(esc).join('<br>')}</p>`;
  return `
    <header class="meta"><span class="tag">${esc(q.field)}</span><a class="label" href="#/q/${esc(q.id)}">${esc(q.label)}</a>${q.review ? '<span class="badge">要確認</span>' : ''}</header>
    ${q.gist.length ? gist : head}
    ${img}
    <div class="more">
      ${q.gist.length ? head : ''}
      <div class="prose">${q.body}</div>
      <p class="answer">答え <strong>${esc(q.answer)}</strong></p>
      ${cols}
      ${pre}
    </div>
    ${actions(q, '<button class="btn" data-act="toggle"><span class="when-closed">解き方と答え</span><span class="when-open">閉じる</span></button>')}`;
}

function columnHtml(c: ColumnItem): string {
  const posts = c.posts
    .map((p, i) => `<li class="post${i >= COLUMN_PREVIEW ? ' extra' : ''}"><div class="prose">${p}</div><span class="pno">${i + 1}/${c.posts.length}</span></li>`)
    .join('');
  const rel = c.related.length
    ? `<p class="links">この話が出る過去問 ${c.related.map((r) => `<a href="#/q/${esc(r.id)}">${esc(r.label)}</a>`).join(' ')}</p>`
    : '';
  const button =
    c.posts.length > COLUMN_PREVIEW
      ? `<button class="btn" data-act="toggle"><span class="when-closed">スレッドを読む（全${c.posts.length}件）</span><span class="when-open">閉じる</span></button>`
      : '<span></span>';
  return `
    <header class="meta"><span class="tag">${esc(c.field)}</span><a class="label" href="#/c/${esc(c.id)}">コラム</a></header>
    <h2 class="ctitle">${esc(c.title)}</h2>
    <ol class="thread">${posts}</ol>
    <div class="more">${rel}</div>
    ${actions(c, button)}`;
}

const basics = items.filter((i): i is BasicItem => i.type === 'b');

function threadHtml(posts: string[]): string {
  return posts
    .map((p, i) => `<li class="post${i >= COLUMN_PREVIEW ? ' extra' : ''}"><div class="prose">${p}</div><span class="pno">${i + 1}/${posts.length}</span></li>`)
    .join('');
}

function basicHtml(b: BasicItem, expanded: boolean): string {
  const rel = b.related.length
    ? `<p class="links">この知識で解ける過去問 ${b.related.map((r) => `<a href="#/q/${esc(r.id)}">${esc(r.label)}</a>`).join(' ')}</p>`
    : '';
  const cols = b.columns.length
    ? `<p class="links">もっと深く ${b.columns.map((c) => `<a href="#/c/${esc(c.id)}">${esc(c.title)}</a>`).join(' ')}</p>`
    : '';
  // 1件だけ開いているときは、次の回へ進めるようにする
  const k = basics.findIndex((x) => x.id === b.id);
  const next = expanded && basics[k + 1]
    ? `<p class="links next">次の回 <a href="#/b/${esc(basics[k + 1].id)}">${esc(basics[k + 1].title)}</a></p>`
    : '';
  const button =
    b.posts.length > COLUMN_PREVIEW
      ? `<button class="btn" data-act="toggle"><span class="when-closed">続きを読む（全${b.posts.length}件）</span><span class="when-open">閉じる</span></button>`
      : '<span></span>';
  return `
    <header class="meta"><span class="tag">${esc(b.field)}</span><a class="label" href="#/b/${esc(b.id)}">入門 ${b.no}/${b.of}</a></header>
    <h2 class="ctitle">${esc(b.title)}</h2>
    <ol class="thread">${threadHtml(b.posts)}</ol>
    <div class="more">${rel}${cols}${next}</div>
    ${actions(b, button)}`;
}

// ---------------------------------------------------------------- 既読判定
// カードの6割以上が画面に1.5秒とどまったら既読にする

const timers = new Map<Element, number>();
const readObserver = new IntersectionObserver(
  (entries) => {
    for (const e of entries) {
      const id = (e.target as HTMLElement).dataset.id!;
      if (e.isIntersecting) {
        if (!timers.has(e.target)) timers.set(e.target, window.setTimeout(() => markRead(id), READ_DELAY_MS));
      } else {
        clearTimeout(timers.get(e.target));
        timers.delete(e.target);
      }
    }
  },
  { threshold: 0.6 },
);

new IntersectionObserver(
  (entries) => {
    if (entries.some((e) => e.isIntersecting) && cursor < order.length) more();
  },
  { rootMargin: '800px 0px' },
).observe($sentinel);

// ---------------------------------------------------------------- 詳細シート
// #/q/<id> と #/c/<id> で1件を開いたまま表示する。戻るで閉じる

let sheetDepth = 0;

function route() {
  const m = location.hash.match(/^#\/([qcb])\/(.+)$/);
  const item = m ? byId.get(decodeURIComponent(m[2])) : undefined;
  if (!item) {
    sheetDepth = 0;
    $sheet.hidden = true;
    document.body.classList.remove('no-scroll');
    return;
  }
  sheetDepth++;
  $sheetBody.replaceChildren(cardElement(item, true));
  $sheet.hidden = false;
  $sheet.scrollTop = 0;
  document.body.classList.add('no-scroll');
  markRead(item.id);
}

function closeSheet() {
  if (sheetDepth > 0 && history.length > 1) history.go(-sheetDepth);
  else {
    history.replaceState(null, '', location.pathname + location.search);
    route();
  }
}

window.addEventListener('hashchange', route);

// ---------------------------------------------------------------- 画像の拡大
// 戻る操作でも閉じられるよう、開くときに履歴を1つ積む

function openLightbox(src: string, alt: string) {
  $lbImg.src = src;
  $lbImg.alt = alt;
  $lightbox.classList.remove('is-zoom');
  $lightbox.hidden = false;
  $lbScroll.scrollTo(0, 0);
  document.body.classList.add('no-scroll');
  history.pushState({ lightbox: true }, '');
}

function hideLightbox() {
  $lightbox.hidden = true;
  drag = null;
  setDrag(0, false);
  $lbImg.removeAttribute('src');
  if ($sheet.hidden) document.body.classList.remove('no-scroll');
}

window.addEventListener('popstate', () => {
  if (!$lightbox.hidden) hideLightbox();
});

// 拡大していないときは、画像が指について上下に動き、遠くまで引くかはじくと閉じる
const DISMISS_PX = 120;
const DISMISS_SPEED = 0.6; // px/ms
let drag: { id: number; y0: number; t0: number; dy: number; lastY: number; lastT: number; v: number } | null = null;
let suppressClick = false;

function setDrag(dy: number, animate: boolean) {
  const fade = Math.max(0, 1 - Math.abs(dy) / 400);
  $lbImg.style.transition = animate ? 'transform 0.2s ease-out' : 'none';
  $lightbox.style.transition = animate ? 'background-color 0.2s ease-out' : 'none';
  $lbImg.style.transform = dy ? `translateY(${dy}px)` : '';
  $lightbox.style.backgroundColor = dy ? `rgb(0 0 0 / ${fade})` : '';
  $lightbox.classList.toggle('is-dragging', dy !== 0);
}

$lbScroll.addEventListener('pointerdown', (ev) => {
  if ($lightbox.classList.contains('is-zoom') || !ev.isPrimary) return;
  $lbScroll.setPointerCapture(ev.pointerId);
  drag = { id: ev.pointerId, y0: ev.clientY, t0: ev.timeStamp, dy: 0, lastY: ev.clientY, lastT: ev.timeStamp, v: 0 };
});

$lbScroll.addEventListener('pointermove', (ev) => {
  if (!drag || ev.pointerId !== drag.id) return;
  drag.dy = ev.clientY - drag.y0;
  const dt = ev.timeStamp - drag.lastT;
  if (dt > 0) drag.v = (ev.clientY - drag.lastY) / dt;
  drag.lastY = ev.clientY;
  drag.lastT = ev.timeStamp;
  if (Math.abs(drag.dy) > 8) setDrag(drag.dy, false);
});

function endDrag(ev: PointerEvent) {
  if (!drag || ev.pointerId !== drag.id) return;
  const { dy, v } = drag;
  drag = null;
  if (Math.abs(dy) <= 8) return setDrag(0, false);
  suppressClick = true;
  const fling = Math.abs(v) > DISMISS_SPEED && Math.sign(v) === Math.sign(dy);
  if (ev.type === 'pointerup' && (Math.abs(dy) > DISMISS_PX || fling)) {
    // 引いた向きへそのまま画面の外まで流してから閉じる
    setDrag(Math.sign(dy) * window.innerHeight, true);
    setTimeout(() => history.back(), 180);
  } else {
    setDrag(0, true);
  }
}
$lbScroll.addEventListener('pointerup', endDrag);
// マウスで引いたときに画像のドラッグ＆ドロップが始まらないようにする
$lbImg.addEventListener('dragstart', (ev) => ev.preventDefault());
$lbScroll.addEventListener('pointercancel', endDrag);

$lbScroll.addEventListener('click', (ev) => {
  if (suppressClick) {
    suppressClick = false;
    return;
  }
  // タップした位置を中心に拡大する
  const zoomed = $lightbox.classList.toggle('is-zoom');
  if (zoomed) {
    const r = $lbImg.getBoundingClientRect();
    const fx = (ev.clientX - r.left) / r.width;
    const fy = (ev.clientY - r.top) / r.height;
    requestAnimationFrame(() => {
      $lbScroll.scrollTo(
        $lbImg.clientWidth * fx - $lbScroll.clientWidth / 2,
        $lbImg.clientHeight * fy - $lbScroll.clientHeight / 2,
      );
    });
  }
});

// ---------------------------------------------------------------- 操作

document.addEventListener('click', (ev) => {
  const t = ev.target as HTMLElement;
  if (t.closest('a')) return;

  const typeBtn = t.closest<HTMLButtonElement>('[data-type]');
  if (typeBtn) {
    type = typeBtn.dataset.type as typeof type;
    document.querySelectorAll('[data-type]').forEach((c) => c.setAttribute('aria-pressed', String((c as HTMLElement).dataset.type === type)));
    window.scrollTo({ top: 0 });
    rebuild();
    return;
  }

  const chip = t.closest<HTMLButtonElement>('[data-filter]');
  if (chip) {
    filter = chip.dataset.filter!;
    document.querySelectorAll('[data-filter]').forEach((c) => c.setAttribute('aria-pressed', String((c as HTMLElement).dataset.filter === filter)));
    window.scrollTo({ top: 0 });
    rebuild();
    return;
  }

  const setting = t.closest<HTMLElement>('[data-setting]')?.dataset.setting;
  if (setting === 'hide-known') {
    setHideKnown(!hideKnown);
    window.scrollTo({ top: 0 });
    return rebuild();
  }

  const act = t.closest<HTMLElement>('[data-act]')?.dataset.act;
  const card = t.closest<HTMLElement>('.card');
  if (act === 'zoom') {
    const img = t.closest('img') as HTMLImageElement;
    return openLightbox(img.currentSrc || img.src, img.alt);
  }
  if (act === 'lb-close') return history.back();
  if (act === 'close') return closeSheet();
  if (act === 'reshuffle') {
    window.scrollTo({ top: 0 });
    return rebuild();
  }
  if (!card) return;
  const id = card.dataset.id!;
  if (act === 'fav') return toggleFav(id);
  if (act === 'known') return toggleKnown(id);
  if (act === 'speak') {
    if (isCurrent(id)) return toggleSpeech();
    return startSpeech(speakable(byId.get(id)!));
  }
  if (act === 'toggle' || (!act && !card.closest('.sheet'))) {
    // カードのどこをタップしても開閉する。文字を選択中なら何もしない
    if (!act && getSelection()?.toString()) return;
    const open = card.classList.toggle('is-open');
    if (open) markRead(id);
    else if (card.getBoundingClientRect().top < 0) card.scrollIntoView({ block: 'start' });
  }
});

// ---------------------------------------------------------------- 読み上げ

function speakable(item: Item) {
  return { id: item.id, title: item.type === 'q' ? item.label : item.title, speech: item.speech };
}

// 読み終えた1件の次。フィードの並びに従い、まだ描画していなければ描画を進める
function nextItem(id: string) {
  const i = order.findIndex((x) => x.id === id);
  if (i < 0 || i + 1 >= order.length) return undefined;
  return speakable(order[i + 1]);
}

function reveal(id: string) {
  if (!$sheet.hidden) return;
  const i = order.findIndex((x) => x.id === id);
  while (i >= cursor && cursor < order.length) more();
  const el = $feed.querySelector<HTMLElement>(`[data-id="${CSS.escape(id)}"]`);
  if (!el) return;
  el.classList.add('is-open');
  el.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

setHideKnown(hideKnown);
initPlayer({ next: nextItem, reveal, done: markRead });

rebuild();
route();

// オフラインで読めるようにする。開発サーバーでは古いキャッシュが紛らわしいので登録しない
if ('serviceWorker' in navigator && !import.meta.env.DEV) {
  navigator.serviceWorker.register('/sw.js').catch(() => {});
}
