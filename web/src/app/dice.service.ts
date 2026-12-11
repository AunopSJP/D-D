import { Injectable, inject, signal } from '@angular/core';
import { ApiService } from './api.service';
import { RollResult } from './models';

@Injectable({ providedIn: 'root' })
export class DiceService {
  private readonly api = inject(ApiService);
  readonly last = signal<RollResult | null>(null);
  readonly history = signal<RollResult[]>([]);
  readonly open = signal(false);
  readonly pending = signal(false);
  readonly mute = signal(localStorage.getItem('arnold-ng-mute') === '1');
  private ac?: AudioContext;

  /** Roll via the NestJS API; fall back to a local roll when it is unreachable. */
  roll(label: string, sides: number, count = 1, bonus = 0, mode: 'normal' | 'adv' | 'dis' = 'normal') {
    const formula = `${count > 1 ? count : ''}d${sides}${bonus ? (bonus > 0 ? '+' : '') + bonus : ''}`;
    this.pending.set(true);
    this.api.roll(formula, mode).subscribe({
      next: (r) => this.finish({ ...r, label }),
      error: () => this.finish(this.localRoll(label, formula, sides, count, bonus, mode)),
    });
  }

  private localRoll(label: string, formula: string, sides: number, count: number, bonus: number, mode: 'normal' | 'adv' | 'dis'): RollResult {
    const isD20 = sides === 20 && count === 1;
    const vals = Array.from({ length: isD20 && mode !== 'normal' ? 2 : count }, () => 1 + Math.floor(Math.random() * sides));
    const keep = isD20 && mode !== 'normal' ? (mode === 'adv' ? Math.max(...vals) : Math.min(...vals)) : null;
    let used = false;
    const dice = vals.map((value) => {
      const dropped = keep !== null && (value !== keep || used);
      if (keep !== null && value === keep) used = true;
      return { value, dropped };
    });
    const total = dice.filter((d) => !d.dropped).reduce((a, d) => a + d.value, 0) + bonus;
    const nat = isD20 ? dice.find((d) => !d.dropped)!.value : 0;
    return { formula, mode, dice, sides, bonus, total, nat, outcome: nat === 20 ? 'crit' : nat === 1 ? 'fail' : 'normal', at: Date.now(), label };
  }

  private finish(r: RollResult) {
    this.pending.set(false);
    this.last.set(r);
    this.history.update((h) => [r, ...h].slice(0, 30));
    this.open.set(true);
    if (r.outcome === 'crit') this.tones([523, 659, 784, 1046], 'triangle');
    else if (r.outcome === 'fail') this.tones([220, 175, 131], 'sawtooth');
    else this.tones([300 + Math.random() * 300], 'square', 0.02);
  }

  toggleMute() {
    this.mute.update((m) => !m);
    localStorage.setItem('arnold-ng-mute', this.mute() ? '1' : '0');
  }

  private tones(freqs: number[], type: OscillatorType, vol = 0.05) {
    if (this.mute()) return;
    try {
      this.ac ??= new AudioContext();
      freqs.forEach((f, i) => {
        const o = this.ac!.createOscillator(); const g = this.ac!.createGain();
        const t = this.ac!.currentTime + i * 0.09;
        o.type = type; o.frequency.value = f;
        g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.22);
        o.connect(g).connect(this.ac!.destination); o.start(t); o.stop(t + 0.25);
      });
    } catch { /* audio unavailable */ }
  }
}
