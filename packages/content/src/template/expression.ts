/**
 * Kleine, sichere Ausdruckssprache für Aufgabenvorlagen (kein `eval`).
 *
 * Unterstützt Zahlen, Zeichenketten ('…' oder "…"), Variablen und Feldzugriff (`ctx.einheit`),
 * Rechenoperatoren `+ - * / % ^`, Vergleiche, `&& || !`, `bedingung ? a : b` und die
 * Funktionen aus {@link FUNCTIONS}. `+` verkettet, sobald eine Seite eine Zeichenkette ist.
 */

export type Value =
  number | string | boolean | { readonly [key: string]: Value } | readonly Value[];
export type Scope = Readonly<Record<string, Value>>;

export class ExpressionError extends Error {
  override readonly name = 'ExpressionError';
  /** `true` = Fehler in der Vorlage selbst (Tippfehler, Syntax) statt Rechenfehler einer Variante */
  constructor(
    message: string,
    readonly fatal = false,
  ) {
    super(message);
  }
}
const fatal = (message: string) => new ExpressionError(message, true);

type Node =
  | { t: 'num'; v: number }
  | { t: 'str'; v: string }
  | { t: 'var'; name: string }
  | { t: 'member'; obj: Node; key: string }
  | { t: 'call'; fn: string; args: Node[] }
  | { t: 'unary'; op: '-' | '!'; arg: Node }
  | { t: 'bin'; op: string; l: Node; r: Node }
  | { t: 'cond'; test: Node; yes: Node; no: Node };

type Token =
  | { k: 'num'; v: number }
  | { k: 'str'; v: string }
  | { k: 'id'; v: string }
  | { k: 'op'; v: string };

const OPERATORS = [
  '&&',
  '||',
  '==',
  '!=',
  '<=',
  '>=',
  '+',
  '-',
  '*',
  '/',
  '%',
  '^',
  '<',
  '>',
  '!',
  '(',
  ')',
  ',',
  '.',
  '?',
  ':',
];

const tokenize = (src: string): Token[] => {
  const tokens: Token[] = [];
  let i = 0;
  while (i < src.length) {
    const ch = src[i]!;
    if (/\s/.test(ch)) {
      i++;
      continue;
    }
    if (/[0-9]/.test(ch) || (ch === '.' && /[0-9]/.test(src[i + 1] ?? ''))) {
      const m = /^[0-9]*\.?[0-9]+(?:e[+-]?[0-9]+)?|^[0-9]+/.exec(src.slice(i))!;
      tokens.push({ k: 'num', v: Number(m[0]) });
      i += m[0].length;
      continue;
    }
    if (/[A-Za-z_äöüÄÖÜß]/.test(ch)) {
      const m = /^[A-Za-z_äöüÄÖÜß][\wäöüÄÖÜß]*/.exec(src.slice(i))!;
      tokens.push({ k: 'id', v: m[0] });
      i += m[0].length;
      continue;
    }
    if (ch === "'" || ch === '"') {
      const end = src.indexOf(ch, i + 1);
      if (end < 0) throw fatal(`Zeichenkette nicht geschlossen: ${src}`);
      tokens.push({ k: 'str', v: src.slice(i + 1, end) });
      i = end + 1;
      continue;
    }
    const op = OPERATORS.find((o) => src.startsWith(o, i));
    if (!op) throw fatal(`Unerwartetes Zeichen „${ch}“ in: ${src}`);
    tokens.push({ k: 'op', v: op });
    i += op.length;
  }
  return tokens;
};

/** Bindungsstärken (größer = bindet stärker) */
const BINARY: Record<string, number> = {
  '||': 1,
  '&&': 2,
  '==': 3,
  '!=': 3,
  '<': 4,
  '<=': 4,
  '>': 4,
  '>=': 4,
  '+': 5,
  '-': 5,
  '*': 6,
  '/': 6,
  '%': 6,
  '^': 8,
};
const UNARY_POWER = 7;

class Parser {
  private pos = 0;
  constructor(
    private readonly tokens: Token[],
    private readonly src: string,
  ) {}

  parse(): Node {
    const node = this.expr();
    if (this.pos < this.tokens.length) throw fatal(`Unerwartetes Ende von „${this.src}“`);
    return node;
  }

  private peek(): Token | undefined {
    return this.tokens[this.pos];
  }

  private isOp(v: string): boolean {
    const t = this.peek();
    return t?.k === 'op' && t.v === v;
  }

  private expect(v: string): void {
    if (!this.isOp(v)) throw fatal(`„${v}“ erwartet in: ${this.src}`);
    this.pos++;
  }

  private expr(): Node {
    const test = this.binary(0);
    if (!this.isOp('?')) return test;
    this.pos++;
    const yes = this.expr();
    this.expect(':');
    return { t: 'cond', test, yes, no: this.expr() };
  }

  private binary(min: number): Node {
    let left = this.unary();
    for (;;) {
      const t = this.peek();
      const power = t?.k === 'op' ? BINARY[t.v] : undefined;
      if (power === undefined || power <= min) return left;
      this.pos++;
      // `^` ist rechtsassoziativ
      const right = this.binary(t!.v === '^' ? power - 1 : power);
      left = { t: 'bin', op: String(t!.v), l: left, r: right };
    }
  }

  private unary(): Node {
    if (this.isOp('-') || this.isOp('!')) {
      const op = (this.tokens[this.pos++] as { v: '-' | '!' }).v;
      return { t: 'unary', op, arg: this.binaryFrom(this.unary(), UNARY_POWER) };
    }
    return this.postfix();
  }

  /** Nach einem unären Operator nur stärker bindende Operatoren (`^`) übernehmen: -2^2 = -4 */
  private binaryFrom(left: Node, min: number): Node {
    let node = left;
    for (;;) {
      const t = this.peek();
      const power = t?.k === 'op' ? BINARY[t.v] : undefined;
      if (power === undefined || power <= min) return node;
      this.pos++;
      node = { t: 'bin', op: String(t!.v), l: node, r: this.binary(power - 1) };
    }
  }

  private postfix(): Node {
    let node = this.primary();
    while (this.isOp('.')) {
      this.pos++;
      const key = this.peek();
      if (key?.k !== 'id') throw fatal(`Feldname erwartet in: ${this.src}`);
      this.pos++;
      node = { t: 'member', obj: node, key: key.v };
    }
    return node;
  }

  private primary(): Node {
    const t = this.peek();
    if (!t) throw fatal(`Ausdruck unvollständig: ${this.src}`);
    this.pos++;
    if (t.k === 'num') return { t: 'num', v: t.v };
    if (t.k === 'str') return { t: 'str', v: t.v };
    if (t.k === 'id') {
      if (!this.isOp('(')) return { t: 'var', name: t.v };
      this.pos++;
      const args: Node[] = [];
      if (!this.isOp(')')) {
        args.push(this.expr());
        while (this.isOp(',')) {
          this.pos++;
          args.push(this.expr());
        }
      }
      this.expect(')');
      return { t: 'call', fn: t.v, args };
    }
    if (t.v === '(') {
      const inner = this.expr();
      this.expect(')');
      return inner;
    }
    throw fatal(`Unerwartetes „${t.v}“ in: ${this.src}`);
  }
}

const cache = new Map<string, Node>();
const parse = (src: string): Node => {
  let node = cache.get(src);
  if (!node) {
    node = new Parser(tokenize(src), src).parse();
    cache.set(src, node);
  }
  return node;
};

/* ---------- Funktionen ---------- */

const EPS = 1e-9;
const num = (v: Value, fn: string): number => {
  if (typeof v !== 'number' || Number.isNaN(v))
    throw new ExpressionError(`${fn}: Zahl erwartet, erhalten ${JSON.stringify(v)}`);
  return v;
};
const gcd2 = (a: number, b: number): number => {
  a = Math.abs(Math.round(a));
  b = Math.abs(Math.round(b));
  while (b) [a, b] = [b, a % b];
  return a;
};
const DEG = Math.PI / 180;
const roundTo = (x: number, digits = 0) => {
  const f = 10 ** digits;
  return Math.round((x + Math.sign(x) * EPS) * f) / f;
};

/** Zahl in österreichischer Schreibweise; `math` = für den LaTeX-Mathemodus (`2{,}5`). */
export const formatNumber = (x: number, digits = 4, math = true, fixed = false): string => {
  if (!Number.isFinite(x)) throw new ExpressionError(`Keine endliche Zahl: ${x}`);
  const r = roundTo(x, digits);
  const abs = Math.abs(r);
  let [int, frac = ''] = (fixed ? abs.toFixed(digits) : String(abs)).split('.');
  if (!fixed && /e/.test(int!))
    [int, frac = ''] = abs.toFixed(digits).replace(/0+$/, '').split('.');
  const group = math ? '\\,' : ' ';
  if (int!.length > 4) int = int!.replace(/\B(?=(\d{3})+(?!\d))/g, group);
  const sep = math ? '{,}' : ',';
  const body = frac ? `${int}${sep}${frac}` : int!;
  return r < 0 ? `-${body}` : body;
};

const fracTex = (p: number, q: number): string => {
  if (q === 0) throw new ExpressionError('frac: Nenner 0');
  if (!Number.isInteger(p) || !Number.isInteger(q))
    throw new ExpressionError(`frac: ganze Zahlen erwartet (${p}/${q})`);
  const g = gcd2(p, q) || 1;
  let a = p / g;
  let b = q / g;
  if (b < 0) [a, b] = [-a, -b];
  if (b === 1) return formatNumber(a);
  return `${a < 0 ? '-' : ''}\\frac{${Math.abs(a)}}{${b}}`;
};

type Fn = (...args: Value[]) => Value;
const unaryMath =
  (f: (x: number) => number, name: string): Fn =>
  (x) =>
    f(num(x, name));

/**
 * Formatierte Zahl aus einem Variantenfeld lesen („1{,}6“, „6.000“, „-\\frac{8}{3}“, „0,85“) – damit
 * Lösungswege mit Feldern rechnen können, die als Text gespeichert sind.
 */
export const parseFormatted = (v: Value): number => {
  if (typeof v === 'number') return v;
  if (typeof v !== 'string')
    throw new ExpressionError(`val: Zahl erwartet, erhalten ${JSON.stringify(v)}`);
  let s = v.replace(/\$|€|\\?%/g, '').replace(/\\[,;!]|\s|~/g, '');
  const neg = s.startsWith('-');
  if (neg) s = s.slice(1);
  const frac = /^\\[dt]?frac\{([^{}]+)\}\{([^{}]+)\}$/.exec(s);
  if (frac) return (neg ? -1 : 1) * (parseFormatted(frac[1]!) / parseFormatted(frac[2]!));
  s = s.replace(/\.(?=\d{3}(?:\D|$))/g, '').replace(/\{,\}|,/g, '.');
  const x = Number(s);
  if (s === '' || Number.isNaN(x))
    throw new ExpressionError(`val: keine Zahl: ${JSON.stringify(v)}`);
  return neg ? -x : x;
};

export const FUNCTIONS: Readonly<Record<string, Fn>> = {
  val: (x) => parseFormatted(x),
  abs: unaryMath(Math.abs, 'abs'),
  sqrt: unaryMath(Math.sqrt, 'sqrt'),
  cbrt: unaryMath(Math.cbrt, 'cbrt'),
  floor: unaryMath(Math.floor, 'floor'),
  ceil: unaryMath(Math.ceil, 'ceil'),
  sign: unaryMath(Math.sign, 'sign'),
  exp: unaryMath(Math.exp, 'exp'),
  ln: unaryMath(Math.log, 'ln'),
  log: (x, b) => Math.log(num(x, 'log')) / Math.log(b === undefined ? 10 : num(b, 'log')),
  sin: unaryMath(Math.sin, 'sin'),
  cos: unaryMath(Math.cos, 'cos'),
  tan: unaryMath(Math.tan, 'tan'),
  /** Winkelfunktionen in Grad */
  sind: unaryMath((x) => Math.sin(x * DEG), 'sind'),
  cosd: unaryMath((x) => Math.cos(x * DEG), 'cosd'),
  tand: unaryMath((x) => Math.tan(x * DEG), 'tand'),
  asind: unaryMath((x) => Math.asin(x) / DEG, 'asind'),
  acosd: unaryMath((x) => Math.acos(x) / DEG, 'acosd'),
  atand: unaryMath((x) => Math.atan(x) / DEG, 'atand'),
  round: (x, d) => roundTo(num(x, 'round'), d === undefined ? 0 : num(d, 'round')),
  min: (...xs) => Math.min(...xs.map((x) => num(x, 'min'))),
  max: (...xs) => Math.max(...xs.map((x) => num(x, 'max'))),
  gcd: (a, b) => gcd2(num(a, 'gcd'), num(b, 'gcd')),
  lcm: (a, b) => {
    const x = num(a, 'lcm');
    const y = num(b, 'lcm');
    return Math.abs(x * y) / (gcd2(x, y) || 1);
  },
  fact: (n) => {
    let r = 1;
    for (let i = 2; i <= num(n, 'fact'); i++) r *= i;
    return r;
  },
  binom: (n, k) => {
    const nn = num(n, 'binom');
    const kk = num(k, 'binom');
    if (kk < 0 || kk > nn) return 0;
    let r = 1;
    for (let i = 1; i <= kk; i++) r = (r * (nn - kk + i)) / i;
    return Math.round(r);
  },
  isInt: (x) => Math.abs(num(x, 'isInt') - Math.round(num(x, 'isInt'))) < EPS,
  /** Zahl für den Mathemodus: `num(2.5)` → `2{,}5` (höchstens d Nachkommastellen) */
  num: (x, d) => formatNumber(num(x, 'num'), d === undefined ? 4 : num(d, 'num')),
  /** Zahl mit genau d Nachkommastellen (Mathemodus): `fix(2.5, 2)` → `2{,}50` */
  fix: (x, d) => formatNumber(num(x, 'fix'), num(d ?? 2, 'fix'), true, true),
  /** Zahl für Fließtext außerhalb von `$…$`: `txt(2.5)` → `2,5` */
  txt: (x, d) => formatNumber(num(x, 'txt'), d === undefined ? 4 : num(d, 'txt'), false),
  /** Vorzeichen mit Abstand für Terme: `pm(-3)` → `- 3`, `pm(4)` → `+ 4` */
  pm: (x) => {
    const v = num(x, 'pm');
    return `${v < 0 ? '-' : '+'} ${formatNumber(Math.abs(v))}`;
  },
  /** Koeffizient vor einer Variablen: 1 → leer, −1 → „-“, sonst die Zahl */
  coef: (x) => {
    const v = num(x, 'coef');
    return v === 1 ? '' : v === -1 ? '-' : formatNumber(v);
  },
  /** Koeffizient mit Vorzeichen für weitere Summanden: `pmcoef(-1)` → `-`, `pmcoef(3)` → `+ 3` */
  pmcoef: (x) => {
    const v = num(x, 'pmcoef');
    const a = Math.abs(v);
    return `${v < 0 ? '-' : '+'} ${a === 1 ? '' : formatNumber(a)}`;
  },
  /** Zahl mit Dezimalpunkt für Funktionsterme in Abbildungen: `dot(-2.5)` → `-2.5` */
  dot: (x, d) => String(roundTo(num(x, 'dot'), d === undefined ? 6 : num(d, 'dot'))),
  /** Zahlenliste für GeoGebra-Eingaben: Dezimalkomma → Punkt, `gg('37,5, 39')` → `37.5, 39` */
  gg: (x) => String(x).replace(/(\d)(?:\{,\}|,)(?=\d)/g, '$1.'),
  /** Geldbetrag im Fließtext mit zwei Nachkommastellen: `eur(1.8)` → `1,80` */
  eur: (x) => formatNumber(num(x, 'eur'), 2, false, true),
  /** Gekürztes Vielfaches von π: `pifrac(2, 6)` → `\frac{\pi}{3}`, `pifrac(4, 1)` → `4\pi` */
  pifrac: (p, q) => {
    const a0 = num(p, 'pifrac');
    const b0 = num(q, 'pifrac');
    const g = gcd2(a0, b0) || 1;
    let a = a0 / g;
    let b = b0 / g;
    if (b < 0) [a, b] = [-a, -b];
    const sign = a < 0 ? '-' : '';
    const top = Math.abs(a) === 1 ? '\\pi' : `${Math.abs(a)}\\pi`;
    return b === 1 ? `${sign}${top}` : `${sign}\\frac{${top}}{${b}}`;
  },
  /** Gekürzter Bruch als LaTeX: `frac(6, -4)` → `-\frac{3}{2}`, `frac(4, 2)` → `2` */
  frac: (p, q) => fracTex(num(p, 'frac'), num(q, 'frac')),
};

const CONSTANTS: Readonly<Record<string, number>> = { pi: Math.PI, e: Math.E };

const truthy = (v: Value) => v !== false && v !== 0 && v !== '';

const evalNode = (n: Node, scope: Scope): Value => {
  switch (n.t) {
    case 'num':
    case 'str':
      return n.v;
    case 'var': {
      if (Object.hasOwn(scope, n.name)) return scope[n.name]!;
      if (Object.hasOwn(CONSTANTS, n.name)) return CONSTANTS[n.name]!;
      throw fatal(`Unbekannte Variable „${n.name}“`);
    }
    case 'member': {
      const obj = evalNode(n.obj, scope);
      if (typeof obj !== 'object' || Array.isArray(obj) || !Object.hasOwn(obj, n.key))
        throw fatal(`Feld „${n.key}“ nicht vorhanden`);
      return (obj as Record<string, Value>)[n.key]!;
    }
    case 'call': {
      const fn = Object.hasOwn(FUNCTIONS, n.fn) ? FUNCTIONS[n.fn] : undefined;
      if (!fn) throw fatal(`Unbekannte Funktion „${n.fn}“`);
      return fn(...n.args.map((a) => evalNode(a, scope)));
    }
    case 'unary': {
      const v = evalNode(n.arg, scope);
      return n.op === '!' ? !truthy(v) : -num(v, '-');
    }
    case 'cond':
      return truthy(evalNode(n.test, scope)) ? evalNode(n.yes, scope) : evalNode(n.no, scope);
    case 'bin': {
      if (n.op === '&&') return truthy(evalNode(n.l, scope)) && truthy(evalNode(n.r, scope));
      if (n.op === '||') return truthy(evalNode(n.l, scope)) || truthy(evalNode(n.r, scope));
      const l = evalNode(n.l, scope);
      const r = evalNode(n.r, scope);
      if (n.op === '==' || n.op === '!=') {
        const eq = typeof l === 'number' && typeof r === 'number' ? Math.abs(l - r) < EPS : l === r;
        return n.op === '==' ? eq : !eq;
      }
      if (n.op === '+' && (typeof l === 'string' || typeof r === 'string'))
        return `${typeof l === 'number' ? formatNumber(l) : String(l)}${typeof r === 'number' ? formatNumber(r) : String(r)}`;
      const a = num(l, n.op);
      const b = num(r, n.op);
      switch (n.op) {
        case '+':
          return a + b;
        case '-':
          return a - b;
        case '*':
          return a * b;
        case '/':
          if (b === 0) throw new ExpressionError('Division durch 0');
          return a / b;
        case '%':
          return ((a % b) + b) % b;
        case '^':
          return a ** b;
        case '<':
          return a < b - EPS;
        case '<=':
          return a <= b + EPS;
        case '>':
          return a > b + EPS;
        case '>=':
          return a >= b - EPS;
      }
      throw new ExpressionError(`Unbekannter Operator ${n.op}`);
    }
  }
};

/** Wertet einen Ausdruck im gegebenen Variablen-Kontext aus. */
export const evaluate = (src: string, scope: Scope = {}): Value => evalNode(parse(src), scope);

export const isTruthy = truthy;

const collectVariables = (n: Node, out: Set<string>): void => {
  switch (n.t) {
    case 'var':
      if (!Object.hasOwn(CONSTANTS, n.name)) out.add(n.name);
      return;
    case 'member':
      return collectVariables(n.obj, out);
    case 'call':
      return n.args.forEach((a) => collectVariables(a, out));
    case 'unary':
      return collectVariables(n.arg, out);
    case 'bin':
      collectVariables(n.l, out);
      return collectVariables(n.r, out);
    case 'cond':
      collectVariables(n.test, out);
      collectVariables(n.yes, out);
      return collectVariables(n.no, out);
    default:
      return;
  }
};

/** Alle Variablen, die ein Ausdruck verwendet (ohne Konstanten wie `pi`). */
export const variablesOf = (src: string): ReadonlySet<string> => {
  const out = new Set<string>();
  collectVariables(parse(src), out);
  return out;
};
