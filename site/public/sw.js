// オフラインでも読めるようにする Service Worker。
// ページは通信を優先して最新を見せ、つながらないときだけ前回の内容を出す。
// 問題画像、図、ビルド済みの JS と CSS は一度読んだらキャッシュから出す。ファイル名が中身ごとに変わるので古くならない。
const PAGES = 'pages-v1';
const FILES = 'files-v1';

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(PAGES).then((c) => c.add('/').catch(() => {})));
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== PAGES && k !== FILES).map((k) => caches.delete(k))),
    ),
  );
  self.clients.claim();
});

// Cloudflare Access の認証切れなどでリダイレクトされた応答は保存しない
const cacheable = (res) => res && res.ok && res.type === 'basic';

self.addEventListener('fetch', (event) => {
  const req = event.request;
  const url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;

  if (req.mode === 'navigate') {
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (cacheable(res)) {
            const copy = res.clone();
            caches.open(PAGES).then((c) => c.put('/', copy));
          }
          return res;
        })
        .catch(() => caches.match('/', { cacheName: PAGES }).then((r) => r || Response.error())),
    );
    return;
  }

  if (/^\/(assets|figures|_astro|icons)\//.test(url.pathname)) {
    event.respondWith(
      caches.open(FILES).then(async (c) => {
        const hit = await c.match(req);
        if (hit) return hit;
        const res = await fetch(req);
        if (cacheable(res)) c.put(req, res.clone());
        return res;
      }),
    );
  }
});
