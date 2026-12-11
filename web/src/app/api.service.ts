import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Character, Meta, RollResult, Spell } from './models';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);
  private readonly base = 'http://localhost:3000/api';

  meta() { return this.http.get<Meta>(`${this.base}/meta`); }
  spells() { return this.http.get<Spell[]>(`${this.base}/spells`); }
  roll(formula: string, mode: 'normal' | 'adv' | 'dis') {
    return this.http.post<RollResult>(`${this.base}/dice/roll`, { formula, mode });
  }
  getCharacter() { return this.http.get<Character>(`${this.base}/character`); }
  saveCharacter(c: Character) { return this.http.put<Character>(`${this.base}/character`, c); }
  resetCharacter() { return this.http.post<Character>(`${this.base}/character/reset`, {}); }
}
