// 読み上げ。端末の音声合成で、ビルド時に作った読み上げ原稿を読む。
// 1件読み終えたらフィードの次の1件へ進む。

export type Speakable = { id: string; title: string; speech: string };

type Hooks = {
  next: (id: string) => Speakable | undefined;
  reveal: (id: string) => void;
  done: (id: string) => void;
};

const RATES = [1, 1.2, 1.5, 0.8];
const CHUNK = 120;
const PREFERRED = /Kyoko|O-ren|Otoya|Hattori|Google 日本語|Nanami|Keita|Haruka|Ayumi|Ichiro/;

const synth = 'speechSynthesis' in window ? window.speechSynthesis : null;

const $bar = document.getElementById('player')!;
const $title = document.getElementById('player-title')!;
const $toggle = document.getElementById('player-toggle')!;
const $rate = document.getElementById('player-rate')!;
const $progress = document.getElementById('player-progress') as HTMLElement;

let hooks: Hooks;
let current: Speakable | null = null;
let parts: string[] = [];
let index = 0;
let playing = false;
let token = 0;
let rate = Number(localStorage.getItem('denken.rate')) || 1;
let voice: SpeechSynthesisVoice | null = null;
let failures = 0;
let wakeLock: { release(): Promise<void> } | null = null;

export const speechSupported = !!synth;

function pickVoice() {
  if (!synth) return;
  const ja = synth.getVoices().filter((v) => v.lang.replace('_', '-').startsWith('ja'));
  voice = ja.find((v) => PREFERRED.test(v.name)) ?? ja.find((v) => v.localService) ?? ja[0] ?? null;
}

// 長い文を一度に渡すと途中で止まるブラウザがあるので、文ごとに区切って順に読む
function split(text: string): string[] {
  const sentences = text
    .split(/\n|(?<=[。！？])/)
    .map((s) => s.trim())
    .filter(Boolean);
  const out: string[] = [];
  for (const s of sentences) {
    if (s.length <= CHUNK) {
      out.push(s);
      continue;
    }
    // 長い1文は読点で分ける
    let buf = '';
    for (const piece of s.split(/(?<=、)/)) {
      if (buf && buf.length + piece.length > CHUNK) {
        out.push(buf);
        buf = '';
      }
      buf += piece;
    }
    if (buf) out.push(buf);
  }
  return out;
}

function speakFrom(i: number) {
  if (!synth || !current) return;
  const my = ++token;
  index = i;
  updateProgress();
  if (i >= parts.length) return finish();
  if (synth.speaking || synth.pending) synth.cancel();
  const u = new SpeechSynthesisUtterance(parts[i]);
  u.lang = 'ja-JP';
  if (voice) u.voice = voice;
  u.rate = rate;
  u.onstart = () => {
    failures = 0;
  };
  u.onend = () => {
    if (my === token && playing) speakFrom(i + 1);
  };
  u.onerror = (e) => {
    if (my !== token || !playing) return;
    if (e.error === 'interrupted' || e.error === 'canceled') return;
    // 音声が使えない端末で次々に飛ばしていかないよう、続けて失敗したら止める
    if (++failures >= 3) return pause();
    speakFrom(i + 1);
  };
  synth.speak(u);
}

function finish() {
  const id = current!.id;
  hooks.done(id);
  const next = hooks.next(id);
  if (next) start(next);
  else stop();
}

function updateProgress() {
  $progress.style.width = parts.length ? `${(index / parts.length) * 100}%` : '0';
}

function setPlaying(on: boolean) {
  playing = on;
  $toggle.textContent = on ? '⏸' : '▶';
  $toggle.setAttribute('aria-label', on ? '一時停止' : '再生');
  document.querySelectorAll('.card.is-speaking').forEach((el) => el.classList.remove('is-speaking'));
  if (current) {
    document
      .querySelectorAll(`.card[data-id="${CSS.escape(current.id)}"]`)
      .forEach((el) => el.classList.toggle('is-speaking', true));
  }
  // 読み上げ中は画面を消さない。画面が消えると止まる端末が多い
  if (on && 'wakeLock' in navigator && !wakeLock) {
    (navigator as any).wakeLock.request('screen').then((l: any) => (wakeLock = l)).catch(() => {});
  } else if (!on && wakeLock) {
    wakeLock.release().catch(() => {});
    wakeLock = null;
  }
}

export function start(item: Speakable) {
  if (!synth) return;
  token++;
  synth.cancel();
  current = item;
  parts = split(item.speech);
  $title.textContent = item.title;
  $bar.hidden = false;
  document.body.classList.add('has-player');
  hooks.reveal(item.id);
  setPlaying(true);
  speakFrom(0);
}

function pause() {
  token++;
  synth?.cancel();
  setPlaying(false);
}

function resume() {
  if (!current) return;
  setPlaying(true);
  speakFrom(index);
}

export function stop() {
  token++;
  synth?.cancel();
  current = null;
  setPlaying(false);
  $bar.hidden = true;
  document.body.classList.remove('has-player');
}

export function isCurrent(id: string): boolean {
  return current?.id === id;
}

export function toggle() {
  if (playing) pause();
  else resume();
}

function skip() {
  if (!current) return;
  const next = hooks.next(current.id);
  if (next) start(next);
  else stop();
}

function back() {
  // 1文戻る
  if (!current) return;
  setPlaying(true);
  speakFrom(Math.max(0, index - 1));
}

function cycleRate() {
  rate = RATES[(RATES.indexOf(rate) + 1) % RATES.length] ?? 1;
  localStorage.setItem('denken.rate', String(rate));
  renderRate();
  if (playing) speakFrom(index);
}


function renderRate() {
  $rate.textContent = `${rate}x`;
}

export function initPlayer(h: Hooks) {
  hooks = h;
  if (!RATES.includes(rate)) rate = 1;
  renderRate();
  if (!synth) return;
  pickVoice();
  synth.addEventListener?.('voiceschanged', pickVoice);
  $bar.addEventListener('click', (ev) => {
    const act = (ev.target as HTMLElement).closest<HTMLElement>('[data-player]')?.dataset.player;
    if (act === 'toggle') toggle();
    else if (act === 'next') skip();
    else if (act === 'back') back();
    else if (act === 'rate') cycleRate();
    else if (act === 'stop') stop();
    else if (act === 'title' && current) hooks.reveal(current.id);
  });
  // 画面に戻ってきたら画面消灯の防止をかけ直す
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible' && playing) {
      wakeLock = null;
      setPlaying(true);
    }
  });
}
