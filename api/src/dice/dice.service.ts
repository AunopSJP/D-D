import { Injectable } from '@nestjs/common';
import { randomInt } from 'node:crypto';
import { RollDto } from './dice.dto';

export interface RollResult {
  formula: string;
  mode: 'normal' | 'adv' | 'dis';
  dice: { value: number; dropped: boolean }[];
  sides: number;
  bonus: number;
  total: number;
  nat: number;
  outcome: 'crit' | 'fail' | 'normal';
  at: number;
}

@Injectable()
export class DiceService {
  roll({ formula, mode = 'normal' }: RollDto): RollResult {
    const m = formula.replace(/\s/g, '').match(/^(\d*)d(\d+)([+-]\d+)?$/i)!;
    const count = Number(m[1] || 1);
    const sides = Number(m[2]);
    const bonus = Number(m[3] || 0);
    const isD20 = sides === 20 && count === 1;

    const rolls = Array.from({ length: isD20 && mode !== 'normal' ? 2 : count }, () => randomInt(1, sides + 1));
    const dice = rolls.map((value) => ({ value, dropped: false }));
    if (isD20 && mode !== 'normal') {
      const keep = mode === 'adv' ? Math.max(...rolls) : Math.min(...rolls);
      const idx = rolls.indexOf(keep);
      dice.forEach((d, i) => (d.dropped = i !== idx));
    }
    const kept = dice.filter((d) => !d.dropped);
    const total = kept.reduce((a, d) => a + d.value, 0) + bonus;
    const nat = isD20 ? kept[0].value : 0;
    return {
      formula,
      mode,
      dice,
      sides,
      bonus,
      total,
      nat,
      outcome: nat === 20 ? 'crit' : nat === 1 ? 'fail' : 'normal',
      at: Date.now(),
    };
  }
}
