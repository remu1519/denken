// 解説とコラムの Markdown を、読み上げ用の平文に直す。
// 数式は KaTeX 記法のまま渡すと端末の音声合成がうまく読めないので、
// 「キュー イコール シー ブイ」「2分の1」のような日本語の読みに置き換える。

const LATIN: Record<string, string> = {
  a: 'エー', b: 'ビー', c: 'シー', d: 'ディー', e: 'イー', f: 'エフ', g: 'ジー', h: 'エイチ',
  i: 'アイ', j: 'ジェー', k: 'ケー', l: 'エル', m: 'エム', n: 'エヌ', o: 'オー', p: 'ピー',
  q: 'キュー', r: 'アール', s: 'エス', t: 'ティー', u: 'ユー', v: 'ブイ', w: 'ダブリュー',
  x: 'エックス', y: 'ワイ', z: 'ゼット',
};

const GREEK: Record<string, string> = {
  alpha: 'アルファ', beta: 'ベータ', gamma: 'ガンマ', delta: 'デルタ', Delta: 'デルタ',
  epsilon: 'イプシロン', varepsilon: 'イプシロン', zeta: 'ゼータ', eta: 'イータ',
  theta: 'シータ', Theta: 'シータ', kappa: 'カッパ', lambda: 'ラムダ', mu: 'ミュー', nu: 'ニュー',
  xi: 'クサイ', pi: 'パイ', rho: 'ロー', sigma: 'シグマ', Sigma: 'シグマ', tau: 'タウ',
  phi: 'ファイ', varphi: 'ファイ', Phi: 'ファイ', chi: 'カイ', psi: 'プサイ', Psi: 'プサイ',
  omega: 'オメガ', Omega: 'オーム', ell: 'エル', infty: '無限大',
};

const GREEK_CHARS: Record<string, string> = {
  α: 'アルファ', β: 'ベータ', γ: 'ガンマ', δ: 'デルタ', Δ: 'デルタ', ε: 'イプシロン', θ: 'シータ',
  λ: 'ラムダ', μ: 'ミュー', π: 'パイ', ρ: 'ロー', σ: 'シグマ', τ: 'タウ', φ: 'ファイ', Φ: 'ファイ',
  ψ: 'プサイ', Ψ: 'プサイ', ω: 'オメガ', Ω: 'オーム',
};

const SYMBOLS: Record<string, string> = {
  times: 'かける', cdot: 'かける', div: 'わる', pm: 'プラスマイナス', mp: 'マイナスプラス',
  approx: 'ほぼ', fallingdotseq: 'ほぼ', simeq: 'ほぼ', sim: 'およそ', propto: 'に比例して',
  to: 'から', rightarrow: 'から', Rightarrow: 'すると', therefore: 'よって', because: 'なぜなら',
  le: '以下', leq: '以下', ge: '以上', geq: '以上', ne: 'ノットイコール', neq: 'ノットイコール',
  gg: 'よりずっと大きい', ll: 'よりずっと小さい', angle: '角', circ: '度', degree: '度',
  sum: 'シグマ', int: 'インテグラル', oint: '周回積分', partial: 'デル', cdots: '', ldots: '',
  sin: 'サイン', cos: 'コサイン', tan: 'タンジェント', log: 'ログ', ln: 'ログ', exp: 'エクスポネンシャル',
  max: 'マックス', min: 'ミン', lim: 'リミット', perp: '垂直', parallel: '平行',
};

const IGNORE = new Set([
  'left', 'right', 'big', 'Big', 'bigg', 'Bigg', 'displaystyle', 'textstyle', 'quad', 'qquad',
  'dot', 'ddot', ',', ';', ':', '!', ' ', 'boldsymbol', 'mathbf', 'bm',
]);

const OPS: Record<string, string> = {
  '=': 'イコール', '+': 'プラス', '-': 'マイナス', '−': 'マイナス', '×': 'かける', '÷': 'わる',
  '/': 'わる', '<': '小なり', '>': '大なり', '≒': 'ほぼ', '≈': 'ほぼ', ',': '、', '→': 'から',
  '%': 'パーセント', '!': '階乗', '′': 'ダッシュ', "'": 'ダッシュ',
};

// ---------------------------------------------------------------- 単位

const UNIT_BASE: Record<string, string> = {
  V: 'ボルト', A: 'アンペア', Ω: 'オーム', W: 'ワット', J: 'ジュール', F: 'ファラド', H: 'ヘンリー',
  C: 'クーロン', s: '秒', m: 'メートル', Hz: 'ヘルツ', Wb: 'ウェーバ', T: 'テスラ', N: 'ニュートン',
  var: 'バール', VA: 'ボルトアンペア', rad: 'ラジアン', eV: '電子ボルト', dB: 'デシベル', '%': 'パーセント',
  S: 'ジーメンス', h: '時間', K: 'ケルビン', g: 'グラム', '°': '度', min: '分',
};
const PREFIX: Record<string, string> = {
  k: 'キロ', M: 'メガ', G: 'ギガ', m: 'ミリ', μ: 'マイクロ', u: 'マイクロ', n: 'ナノ', p: 'ピコ',
};

function unitPart(u: string): string | null {
  let sq = '';
  if (/[²2]$/.test(u) && u.length > 1) {
    sq = '平方';
    u = u.slice(0, -1);
  } else if (/[³3]$/.test(u) && u.length > 1) {
    sq = '立方';
    u = u.slice(0, -1);
  }
  if (UNIT_BASE[u]) return sq + UNIT_BASE[u];
  const p = PREFIX[u[0]];
  if (p && UNIT_BASE[u.slice(1)]) return sq + p + UNIT_BASE[u.slice(1)];
  return null;
}

// "kV/mm" → "キロボルト毎ミリメートル"。単位として読めなければ null
export function unitReading(s: string): string | null {
  const t = s.trim();
  if (!t) return null;
  const per = t.split('/');
  const out: string[] = [];
  for (const [i, chunk] of per.entries()) {
    const parts = chunk.split(/[·・⋅*]/).filter(Boolean);
    if (!parts.length) return null;
    const read = parts.map(unitPart);
    if (read.some((r) => r === null)) return null;
    out.push((i > 0 ? '毎' : '') + read.join(''));
  }
  return out.join('');
}

// ---------------------------------------------------------------- 数式

type Tok = { k: 'cmd' | 'ch'; v: string };

function tokenize(tex: string): Tok[] {
  const toks: Tok[] = [];
  let i = 0;
  while (i < tex.length) {
    const c = tex[i];
    if (c === '\\') {
      const m = tex.slice(i + 1).match(/^([a-zA-Z]+|.)/);
      const name = m ? m[1] : '';
      toks.push({ k: 'cmd', v: name });
      i += 1 + name.length;
    } else {
      toks.push({ k: 'ch', v: c });
      i++;
    }
  }
  return toks;
}

class TexReader {
  private i = 0;
  private toks: Tok[];
  constructor(toks: Tok[]) {
    this.toks = toks;
  }

  private peek(): Tok | undefined {
    return this.toks[this.i];
  }

  private skipSpace() {
    while (this.peek()?.k === 'ch' && /\s/.test(this.peek()!.v)) this.i++;
  }

  // { ... } の中身か、次の1要素
  private arg(): string {
    this.skipSpace();
    const t = this.peek();
    if (!t) return '';
    if (t.k === 'ch' && t.v === '{') {
      this.i++;
      const s = this.seq('}');
      this.i++;
      return s;
    }
    return this.atom();
  }

  // { ... } の中身を生の文字列で取る。\text 用
  private rawArg(): string {
    this.skipSpace();
    const t = this.peek();
    if (!t) return '';
    if (!(t.k === 'ch' && t.v === '{')) {
      this.i++;
      return t.v;
    }
    this.i++;
    let depth = 1;
    let s = '';
    while (this.i < this.toks.length) {
      const u = this.toks[this.i++];
      if (u.k === 'ch' && u.v === '{') depth++;
      if (u.k === 'ch' && u.v === '}' && --depth === 0) break;
      s += u.k === 'cmd' ? (GREEK_CHARS_BY_NAME[u.v] ?? '') : u.v;
    }
    return s;
  }

  private optArg(): string | null {
    this.skipSpace();
    const t = this.peek();
    if (!(t?.k === 'ch' && t.v === '[')) return null;
    this.i++;
    const s = this.seq(']');
    this.i++;
    return s;
  }

  seq(end?: string): string {
    const out: string[] = [];
    while (this.i < this.toks.length) {
      const t = this.peek()!;
      if (end && t.k === 'ch' && t.v === end) break;
      if (t.k === 'ch' && t.v === '}') {
        // 対応のない閉じ括弧は飛ばす
        this.i++;
        if (end) break;
        continue;
      }
      const s = this.atom();
      if (s) out.push(s);
    }
    return out.join(' ').replace(/\s+/g, ' ').trim();
  }

  private atom(): string {
    const t = this.toks[this.i++];
    if (!t) return '';
    if (t.k === 'ch') return this.char(t.v);
    return this.command(t.v);
  }

  private char(c: string): string {
    if (/\s/.test(c)) return '';
    if (/[0-9.]/.test(c)) {
      let num = c;
      while (this.peek()?.k === 'ch' && /[0-9.]/.test(this.peek()!.v)) num += this.toks[this.i++].v;
      return num + this.post();
    }
    if (c === '^' || c === '_') return this.char2(c);
    if (c === '{') {
      const s = this.seq('}');
      this.i++;
      return s + this.post();
    }
    if (c === '(' || c === ')' || c === '[' || c === ']' || c === '|' || c === '&') return c === ')' ? this.post() : '';
    if (/[a-zA-Z]/.test(c)) return (LATIN[c.toLowerCase()] ?? c) + this.post();
    if (GREEK_CHARS[c]) return GREEK_CHARS[c] + this.post();
    if (OPS[c]) return OPS[c];
    return c;
  }

  private char2(c: string): string {
    // 先頭に来た ^ や _ は前の要素につなげずに読む
    const a = this.arg();
    return c === '^' ? exponent(a) : a;
  }

  // 直後の添え字とべき乗を読む
  private post(): string {
    let s = '';
    for (;;) {
      this.skipSpaceNoBreak();
      const t = this.peek();
      if (t?.k === 'ch' && t.v === '_') {
        this.i++;
        s += ' ' + this.arg();
      } else if (t?.k === 'ch' && t.v === '^') {
        this.i++;
        s += exponent(this.arg());
      } else if (t?.k === 'ch' && (t.v === "'" || t.v === '′')) {
        this.i++;
        s += ' ダッシュ';
      } else break;
    }
    return s;
  }

  private skipSpaceNoBreak() {
    // 添え字の前の空白は KaTeX でも無視される
    let j = this.i;
    while (this.toks[j]?.k === 'ch' && this.toks[j].v === ' ') j++;
    const t = this.toks[j];
    if (t?.k === 'ch' && (t.v === '_' || t.v === '^')) this.i = j;
  }

  private command(name: string): string {
    switch (name) {
      case 'frac':
      case 'dfrac':
      case 'tfrac':
      case 'cfrac': {
        const a = this.arg();
        const b = this.arg();
        return `${b} 分の ${a}` + this.post();
      }
      case 'sqrt': {
        const n = this.optArg();
        const a = this.arg();
        return (n ? `${n}乗根 ${a}` : `ルート ${a}`) + this.post();
      }
      case 'text':
      case 'mathrm':
      case 'textrm':
      case 'mathit':
      case 'operatorname':
      case 'textbf':
      case 'mbox': {
        const raw = this.rawArg();
        return plainText(raw) + this.post();
      }
      case 'vec':
        return `ベクトル ${this.arg()}` + this.post();
      case 'overline':
      case 'bar':
        return `${this.arg()} バー` + this.post();
      case 'hat':
        return `${this.arg()} ハット` + this.post();
      case 'dot':
      case 'ddot':
      case 'boldsymbol':
      case 'mathbf':
      case 'bm':
        return this.arg() + this.post();
      case 'mu': {
        // \mu\text{F} は単位のマイクロ
        this.skipSpace();
        const t = this.peek();
        if (t?.k === 'cmd' && (t.v === 'text' || t.v === 'mathrm')) {
          const save = this.i;
          this.i++;
          const raw = this.rawArg();
          const u = unitReading(raw);
          if (u) return 'マイクロ' + u;
          this.i = save;
        }
        return 'ミュー' + this.post();
      }
      case 'left':
      case 'right':
        // 次の括弧記号ごと読み飛ばす
        if (this.peek()) this.i++;
        return '';
    }
    if (GREEK[name]) return GREEK[name] + this.post();
    if (name in SYMBOLS) return SYMBOLS[name] + this.post();
    if (IGNORE.has(name)) return '';
    if (name === '%') return 'パーセント';
    if (name === '{' || name === '}') return '';
    return '';
  }
}

const GREEK_CHARS_BY_NAME: Record<string, string> = {
  Omega: 'Ω', mu: 'μ', pi: 'π', varepsilon: 'ε', epsilon: 'ε', omega: 'ω', Phi: 'Φ', phi: 'φ',
  Delta: 'Δ', theta: 'θ', tau: 'τ', circ: '°',
};

function exponent(e: string): string {
  const t = e.trim();
  if (t === '度') return ' 度';
  if (t === '2') return 'の2乗';
  if (t === '3') return 'の3乗';
  if (!t) return '';
  return `の ${t} 乗`;
}

export function texToSpeech(tex: string): string {
  return new TexReader(tokenize(tex)).seq().replace(/\s+/g, ' ').trim();
}

// ---------------------------------------------------------------- 平文

// 数式の外にある文字を読みやすくする
function plainText(s: string): string {
  return s
    .replace(/\[([^\]\n]{1,12})\]/g, (m, u) => {
      const r = unitReading(u);
      return r ? ` ${r}` : u;
    })
    .replace(/^\s*([a-zA-Zμ°%Ω][a-zA-ZΩ/·²]*)\s*$/, (m, u) => unitReading(u) ?? m)
    .replace(/√\s*([0-9A-Za-z]+)/g, 'ルート $1')
    .replace(/([0-9.]+|π)\/([0-9.]+)/g, '$2分の$1')
    .replace(/[αβγδΔεθλμπρστφΦψΨωΩ]/g, (c) => GREEK_CHARS[c])
    .replace(/[≒≈]/g, 'ほぼ')
    .replace(/([A-Za-z])['′]/g, '$1ダッシュ')
    .replace(/\s=\s/g, ' イコール ')
    .replace(/→/g, '、')
    .replace(/×/g, 'かける')
    .replace(/÷/g, 'わる');
}

export function markdownToSpeech(md: string): string {
  const out: string[] = [];
  const text = md
    .replace(/!\[[^\]]*\]\([^)]*\)/g, '')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/\*\*|__|`/g, '');

  // 独立した数式とインラインの数式を読みに置き換える
  const withMath = text
    // 独立した数式は前後の文とつなげて1文として読む
    .replace(/\n*\$\$([\s\S]*?)\$\$\n*/g, (_, tex) => ` \u0000${texToSpeech(tex)}\u0001 `)
    .replace(/\$([^$\n]+?)\$/g, (_, tex) => ` \u0000${texToSpeech(tex)}\u0001 `);

  for (let line of withMath.split('\n')) {
    line = line.trim();
    if (!line) continue;
    const h = line.match(/^#+\s*(.+)$/);
    if (h) {
      out.push(`${h[1].trim()}。`);
      continue;
    }
    line = line
      .replace(/^(\d+)[.)]\s+/, '$1、')
      .replace(/^[-*+]\s+/, '')
      .replace(/^\(([a-z])\)\s*/i, (_, c) => `${LATIN[c.toLowerCase()]}、`);
    // 数式の部分は平文の置き換えを通さない
    const parts = line.split(/\u0000|\u0001/);
    line = parts.map((p, i) => (i % 2 ? p : plainText(p))).join('');
    line = line.replace(/\s+/g, ' ').trim();
    if (!/[。！？]$/.test(line)) line += '。';
    out.push(line);
  }
  return out.join('\n');
}

// "(a) (2)　(b) (4)" → "エーは2、ビーは4"
export function answerSpeech(answer: string): string {
  const pairs = [...answer.matchAll(/\(([a-z])\)\s*\((\d+)\)/gi)];
  if (pairs.length) return pairs.map(([, k, v]) => `${LATIN[k.toLowerCase()]}は${v}`).join('、');
  const m = answer.match(/\((\d+)\)/);
  return m ? m[1] : answer;
}
