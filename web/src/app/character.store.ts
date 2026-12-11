import { Injectable, computed, effect, inject, signal } from '@angular/core';
import { ApiService } from './api.service';
import { AbilityKey, Character, Meta, Spell } from './models';

const LS_KEY = 'arnold-ng-character-v1';
const LS_THEME = 'arnold-ng-theme';
const clamp = (n: number, a: number, b: number) => Math.max(a, Math.min(b, n));

@Injectable({ providedIn: 'root' })
export class CharacterStore {
  private readonly api = inject(ApiService);

  readonly meta = signal<Meta | null>(null);
  readonly spells = signal<Spell[]>([]);
  readonly loadError = signal(false);
  readonly sync = signal<'idle' | 'saving' | 'saved' | 'offline'>('idle');
  readonly theme = signal<'tavern' | 'parchment'>((localStorage.getItem(LS_THEME) as 'tavern' | 'parchment') ?? 'tavern');
  readonly c = signal<Character | null>(null);
  private saveTimer?: ReturnType<typeof setTimeout>;

  // ---------- derived numbers ----------
  readonly lv = computed(() => this.c()?.lv ?? 1);
  readonly pb = computed(() => 2 + Math.floor((this.lv() - 1) / 4));
  readonly mod = (a: AbilityKey) => Math.floor(((this.c()?.abil[a] ?? 10) - 10) / 2);
  readonly maxHp = computed(() => {
    const con = this.mod('CON');
    return Math.max(1, 8 + con + (this.lv() - 1) * (5 + con));
  });
  readonly ac = computed(() => {
    const c = this.c(); const m = this.meta();
    if (!c || !m) return 10;
    const a = m.armors.find((x) => x.key === c.armor) ?? m.armors[0];
    return a.base + this.mod('DEX');
  });
  readonly initiative = computed(() => this.mod('DEX') + (this.lv() >= 2 ? Math.floor(this.pb() / 2) : 0));
  readonly spellDc = computed(() => 8 + this.pb() + this.mod('CHA'));
  readonly spellAtk = computed(() => this.pb() + this.mod('CHA'));
  readonly biMax = computed(() => Math.max(1, this.mod('CHA')));
  readonly biDie = computed(() => (this.lv() >= 15 ? 12 : this.lv() >= 10 ? 10 : this.lv() >= 5 ? 8 : 6));
  readonly slotsMax = computed(() => this.meta()?.slotTable[this.lv()] ?? []);
  readonly hpPct = computed(() => Math.round(((this.c()?.hp ?? 0) / this.maxHp()) * 100));
  readonly lowHp = computed(() => this.hpPct() > 0 && this.hpPct() <= 25);
  readonly down = computed(() => (this.c()?.hp ?? 1) === 0);
  readonly cantripMax = computed(() => (this.lv() >= 10 ? 4 : this.lv() >= 4 ? 3 : 2));
  readonly spellsKnownMax = computed(() => this.meta()?.knownByLevel[this.lv() - 1] ?? 4);

  saveBonus = (a: AbilityKey) => this.mod(a) + (a === 'DEX' || a === 'CHA' ? this.pb() : 0);
  skillBonus = (name: string, ability: AbilityKey) => {
    const p = this.c()?.prof[name] ?? 0;
    const jat = this.lv() >= 2 && p === 0 ? Math.floor(this.pb() / 2) : 0;
    return this.mod(ability) + p * this.pb() + jat;
  };

  constructor() {
    document.documentElement.setAttribute('data-theme', this.theme());
    effect(() => {
      const t = this.theme();
      document.documentElement.setAttribute('data-theme', t);
      localStorage.setItem(LS_THEME, t);
    });
    this.load();
  }

  load() {
    this.loadError.set(false);
    this.api.meta().subscribe({
      next: (m) => this.meta.set(m),
      error: () => this.loadError.set(true),
    });
    this.api.spells().subscribe({ next: (s) => this.spells.set(s), error: () => this.loadError.set(true) });
    const cached = localStorage.getItem(LS_KEY);
    if (cached) this.c.set(JSON.parse(cached));
    this.api.getCharacter().subscribe({
      next: (srv) => { if (!cached) this.c.set(srv); this.sync.set('saved'); },
      error: () => this.sync.set('offline'),
    });
  }

  /** Immutable update + debounced persist (localStorage immediately, API after 500ms). */
  patch(fn: (c: Character) => Character | void) {
    const cur = this.c();
    if (!cur) return;
    const draft = structuredClone(cur);
    const next = fn(draft) ?? draft;
    next.hp = clamp(next.hp, 0, this.maxHpFor(next));
    this.c.set(next);
    localStorage.setItem(LS_KEY, JSON.stringify(next));
    this.sync.set('saving');
    clearTimeout(this.saveTimer);
    this.saveTimer = setTimeout(() => {
      this.api.saveCharacter(next).subscribe({ next: () => this.sync.set('saved'), error: () => this.sync.set('offline') });
    }, 500);
  }

  private maxHpFor(c: Character) {
    const con = Math.floor((c.abil.CON - 10) / 2);
    return Math.max(1, 8 + con + (c.lv - 1) * (5 + con));
  }

  // ---------- actions ----------
  damage(n: number) {
    this.patch((c) => {
      let left = n;
      const t = Math.min(c.temp, left); c.temp -= t; left -= t;
      c.hp = Math.max(0, c.hp - left);
      if (c.hp === 0) c.conc = null;
    });
  }
  heal(n: number) {
    this.patch((c) => { if (c.hp === 0) { c.dsS = 0; c.dsF = 0; } c.hp += n; });
  }
  shortRest() {
    this.patch((c) => { if (c.lv >= 5) c.biUsed = 0; });
  }
  longRest() {
    this.patch((c) => {
      c.hp = this.maxHpFor(c); c.temp = 0; c.biUsed = 0; c.luckUsed = 0; c.slotUsed = Array(9).fill(0);
      c.hdUsed = Math.max(0, c.hdUsed - Math.max(1, Math.floor(c.lv / 2)));
      c.exh = Math.max(0, c.exh - 1); c.dsS = 0; c.dsF = 0; c.conc = null;
    });
  }
  reset() {
    this.api.resetCharacter().subscribe({
      next: (c) => { localStorage.setItem(LS_KEY, JSON.stringify(c)); this.c.set(c); this.sync.set('saved'); },
      error: () => this.sync.set('offline'),
    });
  }
  toggleTheme() { this.theme.update((t) => (t === 'tavern' ? 'parchment' : 'tavern')); }
}
