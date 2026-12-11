export type AbilityKey = 'STR' | 'DEX' | 'CON' | 'INT' | 'WIS' | 'CHA';

export interface Spell {
  id: string; name: string; lv: number; school: string; time: string;
  range: string; dur: string; c: boolean; r: boolean; desc: string;
}

export interface Meta {
  abilities: { key: AbilityKey; th: string }[];
  skills: { name: string; ability: AbilityKey; th: string }[];
  armors: { key: string; label: string; base: number }[];
  conditions: { key: string; label: string }[];
  slotTable: Record<string, number[]>;
  knownByLevel: number[];
  features: Record<string, string>;
  views: Record<string, { t: string; d: string; b: string }>;
}

export interface Item { n: string; q: number; t: string }

export interface Character {
  lv: number;
  abil: Record<AbilityKey, number>;
  hp: number; temp: number; hdUsed: number; biUsed: number; luckUsed: number;
  slotUsed: number[];
  prof: Record<string, number>;
  known: string[];
  conc: string | null;
  dsS: number; dsF: number;
  armor: string;
  cond: Record<string, boolean>;
  exh: number;
  combat: boolean;
  coins: { cp: number; sp: number; ep: number; gp: number; pp: number };
  inv: Item[];
  notes: string;
  view: string;
  petHp: number;
}

export interface RollResult {
  label?: string;
  formula: string;
  mode: 'normal' | 'adv' | 'dis';
  dice: { value: number; dropped: boolean }[];
  sides: number; bonus: number; total: number; nat: number;
  outcome: 'crit' | 'fail' | 'normal';
  at: number;
}
