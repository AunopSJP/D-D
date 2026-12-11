import { Injectable } from '@nestjs/common';
import { AB } from '../data/ab';
import { AB_TH } from '../data/ab_th';
import { ARMORS } from '../data/armors';
import { CONDS } from '../data/conds';
import { FEATS } from '../data/feats';
import { KNOWN } from '../data/known';
import { SKILLS } from '../data/skills';
import { SLOT_TABLE } from '../data/slot_table';
import { SP } from '../data/sp';
import { VIEWS } from '../data/views';

export interface Spell {
  id: string;
  name: string;
  lv: number;
  school: string;
  time: string;
  range: string;
  dur: string;
  c: boolean;
  r: boolean;
  desc: string;
}

export interface SpellQuery {
  q?: string;
  level?: number;
  concentration?: boolean;
  ritual?: boolean;
}

@Injectable()
export class GameService {
  private readonly spells: Spell[] = SP;

  meta() {
    return {
      abilities: (AB as string[]).map((k) => ({ key: k, th: AB_TH[k] })),
      skills: (SKILLS as string[][]).map(([name, ability, th]) => ({ name, ability, th })),
      armors: Object.entries(ARMORS).map(([key, v]: [string, any]) => ({ key, label: v[0], base: v[1] })),
      conditions: (CONDS as string[][]).map(([key, label]) => ({ key, label })),
      slotTable: SLOT_TABLE,
      knownByLevel: KNOWN,
      features: FEATS,
      views: VIEWS,
    };
  }

  findSpells(query: SpellQuery): Spell[] {
    const q = query.q?.trim().toLowerCase();
    return this.spells.filter(
      (s) =>
        (query.level === undefined || s.lv === query.level) &&
        (!query.concentration || s.c) &&
        (!query.ritual || s.r) &&
        (!q || s.name.toLowerCase().includes(q) || s.desc.toLowerCase().includes(q) || s.school.toLowerCase().includes(q)),
    );
  }
}
