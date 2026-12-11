import { Injectable } from '@nestjs/common';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { CharacterDto } from './character.dto';

export const freshCharacter = (): CharacterDto => ({
  lv: 1,
  abil: { STR: 8, DEX: 15, CON: 14, INT: 10, WIS: 12, CHA: 17 },
  hp: 10, temp: 0, hdUsed: 0, biUsed: 0, luckUsed: 0,
  slotUsed: Array(9).fill(0),
  prof: { Persuasion: 1, Deception: 1, Insight: 1, Stealth: 1, Perception: 1, 'Animal Handling': 1, Survival: 1 },
  known: ['vm', 'mi', 'hw', 'sl', 'ds', 'dw'],
  conc: null, dsS: 0, dsF: 0, armor: 'leather', cond: {}, exh: 0, combat: false,
  coins: { cp: 0, sp: 0, ep: 0, gp: 10, pp: 0 },
  inv: [
    { n: 'Rapier', q: 1, t: '1d8 piercing, finesse' },
    { n: 'Dagger', q: 1, t: '1d4 piercing, finesse, ขว้าง 20/60' },
    { n: 'Leather Armor', q: 1, t: 'AC 11 + DEX' },
    { n: 'Lute', q: 1, t: 'Spellcasting focus' },
    { n: 'กล้องส่องทางทองเหลืองของปู่', q: 1, t: 'ของสืบทอดจากปู่ ไม่มีเวท' },
    { n: "Entertainer's Pack", q: 1, t: 'เป้สะพาย, ผ้าปูนอน, ชุดแสดง 2 ชุด, เทียน 5 อัน, เสบียง 5 วัน, Disguise Kit' },
  ],
  notes: '', view: 'arnold', petHp: 5,
});

@Injectable()
export class CharacterService {
  private readonly file = join(process.cwd(), 'storage', 'character.json');

  get(): CharacterDto {
    if (!existsSync(this.file)) return freshCharacter();
    try {
      return { ...freshCharacter(), ...JSON.parse(readFileSync(this.file, 'utf8')) };
    } catch {
      return freshCharacter();
    }
  }

  save(dto: CharacterDto): CharacterDto {
    mkdirSync(dirname(this.file), { recursive: true });
    writeFileSync(this.file, JSON.stringify(dto, null, 2), 'utf8');
    return dto;
  }

  reset(): CharacterDto {
    return this.save(freshCharacter());
  }
}
