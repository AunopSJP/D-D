import { Component, computed, inject, signal } from '@angular/core';
import { NgIcon } from '@ng-icons/core';
import {
  createFilteredRowModel, createSortedRowModel, filterFn_includesString, globalFilteringFeature, injectTable,
  rowSortingFeature, columnFilteringFeature, sortFn_alphanumeric, sortFn_basic, tableFeatures, type SortingState,
} from '@tanstack/angular-table';
import { CharacterStore } from './character.store';
import { DiceService } from './dice.service';
import { Spell } from './models';

const features = tableFeatures({
  rowSortingFeature,
  columnFilteringFeature,
  globalFilteringFeature,
  sortedRowModel: createSortedRowModel(),
  filteredRowModel: createFilteredRowModel(),
  sortFns: { alphanumeric: sortFn_alphanumeric, basic: sortFn_basic },
  filterFns: { includesString: filterFn_includesString },
});

@Component({
  selector: 'app-spells-tab',
  imports: [NgIcon],
  template: `
  <div class="space-y-4">
    <!-- casting summary -->
    <section class="card bg-base-100 shadow-sm border border-base-300">
      <div class="card-body p-4 gap-3">
        <div class="flex flex-wrap items-center gap-2">
          <h2 class="card-title text-base mr-auto"><ng-icon name="lucideWand" class="text-primary" /> พลังเวท</h2>
          <div class="badge badge-soft badge-primary font-mono">DC {{ s.spellDc() }}</div>
          <button class="badge badge-soft badge-accent font-mono cursor-pointer" (click)="dice.roll('โจมตีเวท', 20, 1, s.spellAtk())">ATK {{ fmt(s.spellAtk()) }}</button>
          <div class="badge badge-ghost font-mono">รู้ {{ knownCount() }}/{{ s.spellsKnownMax() }}</div>
        </div>
        <div class="grid gap-2">
          @for (max of s.slotsMax(); track $index; let i = $index) {
            <div class="flex items-center gap-3">
              <span class="w-14 text-xs font-semibold opacity-70">ระดับ {{ i + 1 }}</span>
              <div class="flex gap-1.5 flex-wrap">
                @for (p of range(max); track p) {
                  <button class="size-7 rounded-full border-2 border-accent transition-all hover:scale-110"
                    [class.bg-accent]="p >= used(i)" [class.opacity-40]="p < used(i)"
                    [attr.aria-label]="'ช่องเวทระดับ ' + (i + 1) + (p < used(i) ? ' ใช้แล้ว' : ' ว่าง')"
                    (click)="toggleSlot(i, max)"></button>
                }
              </div>
              <span class="ml-auto font-mono text-xs opacity-60">{{ max - used(i) }}/{{ max }}</span>
            </div>
          }
        </div>
        @if (s.c()?.conc; as conc) {
          <div role="alert" class="alert alert-warning alert-soft py-2">
            <ng-icon name="lucideBrain" />
            <span>กำลัง Concentration: <b>{{ nameOf(conc) }}</b></span>
            <button class="btn btn-xs btn-ghost" (click)="s.patch(setConc(null))">หยุด</button>
          </div>
        }
      </div>
    </section>

    <!-- filters -->
    <section class="card bg-base-100 shadow-sm border border-base-300">
      <div class="card-body p-4 gap-3">
        <div class="flex flex-wrap gap-2 items-center">
          <label class="input input-sm grow min-w-48">
            <ng-icon name="lucideSearch" class="opacity-50" />
            <input type="search" placeholder="ค้นหาชื่อ สำนัก หรือคำอธิบาย…" [value]="q()" (input)="q.set($any($event.target).value)" aria-label="ค้นหาเวท" />
          </label>
          <div class="join">
            <button class="btn btn-sm join-item" [class.btn-primary]="mine()" (click)="mine.set(true)">ที่รู้</button>
            <button class="btn btn-sm join-item" [class.btn-primary]="!mine()" (click)="mine.set(false)">ทั้งหมด</button>
          </div>
        </div>
        <div class="flex gap-1 flex-wrap" role="group" aria-label="กรองระดับเวท">
          <button class="btn btn-xs" [class.btn-secondary]="lvl() === null" (click)="lvl.set(null)">ทุกระดับ</button>
          @for (l of range(10); track l) {
            <button class="btn btn-xs font-mono" [class.btn-secondary]="lvl() === l" (click)="lvl.set(l)">{{ l === 0 ? 'Cantrip' : 'Lv ' + l }}</button>
          }
        </div>
      </div>
    </section>

    <!-- table (TanStack Table + DaisyUI) -->
    <section class="card bg-base-100 shadow-sm border border-base-300 overflow-hidden">
      <div class="overflow-x-auto max-h-[60vh]">
        <table class="table table-pin-rows table-sm">
          <thead>
            @for (hg of table.getHeaderGroups(); track hg.id) {
              <tr class="bg-base-200">
                @for (h of hg.headers; track h.id) {
                  <th [attr.aria-sort]="h.column.getIsSorted() === 'asc' ? 'ascending' : h.column.getIsSorted() === 'desc' ? 'descending' : 'none'">
                    @if (h.column.getCanSort()) {
                      <button class="flex items-center gap-1 font-bold" (click)="h.column.toggleSorting()">
                        {{ labels[h.column.id] }}
                        @if (h.column.getIsSorted() === 'asc') { <ng-icon name="lucideChevronUp" size="14" /> }
                        @if (h.column.getIsSorted() === 'desc') { <ng-icon name="lucideChevronDown" size="14" /> }
                      </button>
                    } @else { {{ labels[h.column.id] }} }
                  </th>
                }
              </tr>
            }
          </thead>
          <tbody>
            @for (row of table.getRowModel().rows; track row.id) {
              @let sp = row.original;
              <tr class="hover:bg-base-200/60 cursor-pointer" [class.bg-primary/5]="isKnown(sp.id)" (click)="open.set(open() === sp.id ? null : sp.id)">
                <td class="font-mono text-xs w-10">{{ sp.lv === 0 ? 'C' : sp.lv }}</td>
                <td>
                  <div class="font-semibold flex items-center gap-1.5 flex-wrap">
                    {{ sp.name }}
                    @if (sp.c) { <span class="badge badge-xs badge-warning badge-soft">Conc</span> }
                    @if (sp.r) { <span class="badge badge-xs badge-info badge-soft">Ritual</span> }
                  </div>
                  @if (open() === sp.id) {
                    <div class="mt-2 text-sm opacity-80 leading-relaxed whitespace-normal">{{ sp.desc }}</div>
                    <div class="mt-2 flex gap-2 flex-wrap text-xs font-mono opacity-60">
                      <span>⏱ {{ sp.time }}</span><span>📏 {{ sp.range }}</span><span>⌛ {{ sp.dur }}</span>
                    </div>
                    <div class="mt-3 flex gap-2" (click)="$event.stopPropagation()">
                      @if (isKnown(sp.id)) {
                        @if (sp.lv > 0) { <button class="btn btn-xs btn-accent" (click)="cast(sp)">ร่ายเวท</button> }
                        <button class="btn btn-xs btn-ghost" (click)="toggleKnown(sp.id)">ลืมเวทนี้</button>
                      } @else {
                        <button class="btn btn-xs btn-primary" (click)="toggleKnown(sp.id)">เรียนรู้</button>
                      }
                    </div>
                  }
                </td>
                <td class="text-xs opacity-70 hidden sm:table-cell">{{ sp.school }}</td>
                <td class="text-xs opacity-70 hidden md:table-cell">{{ sp.time }}</td>
              </tr>
            } @empty {
              <tr><td colspan="4" class="text-center py-10 opacity-60">ไม่พบเวทที่ตรงกับตัวกรอง</td></tr>
            }
          </tbody>
        </table>
      </div>
    </section>
  </div>
  `,
})
export class SpellsTab {
  protected readonly s = inject(CharacterStore);
  protected readonly dice = inject(DiceService);
  protected readonly q = signal('');
  protected readonly lvl = signal<number | null>(null);
  protected readonly mine = signal(true);
  protected readonly open = signal<string | null>(null);
  protected readonly sorting = signal<SortingState>([{ id: 'lv', desc: false }]);
  protected readonly labels: Record<string, string> = { lv: 'Lv', name: 'ชื่อเวท', school: 'สำนัก', time: 'เวลาร่าย' };

  private readonly known = computed(() => new Set(this.s.c()?.known ?? []));
  protected readonly knownCount = computed(() => this.s.spells().filter((x) => x.lv > 0 && this.known().has(x.id)).length);
  private readonly data = computed(() =>
    this.s.spells().filter((x) => (this.lvl() === null || x.lv === this.lvl()) && (!this.mine() || this.known().has(x.id))),
  );

  protected readonly table = injectTable(() => ({
    features,
    data: this.data(),
    columns: [
      { accessorKey: 'lv', sortFn: 'basic' },
      { accessorKey: 'name', sortFn: 'alphanumeric' },
      { accessorKey: 'school', sortFn: 'alphanumeric' },
      { accessorKey: 'time', enableSorting: false },
    ] as any,
    getRowId: (r: Spell) => r.id,
    globalFilterFn: 'includesString',
    getColumnCanGlobalFilter: () => true,
    state: { sorting: this.sorting(), globalFilter: this.q() },
    onSortingChange: (u: any) => this.sorting.set(typeof u === 'function' ? u(this.sorting()) : u),
    onGlobalFilterChange: (u: any) => this.q.set(typeof u === 'function' ? u(this.q()) : u),
  }));

  range = (n: number) => Array.from({ length: n }, (_, i) => i);
  fmt = (n: number) => (n >= 0 ? '+' : '−') + Math.abs(n);
  used = (i: number) => this.s.c()?.slotUsed[i] ?? 0;
  isKnown = (id: string) => this.known().has(id);
  nameOf = (id: string) => this.s.spells().find((x) => x.id === id)?.name ?? id;
  setConc = (id: string | null) => (c: any) => { c.conc = id; };

  toggleSlot(i: number, max: number) {
    this.s.patch((c) => { c.slotUsed[i] = c.slotUsed[i] >= max ? 0 : c.slotUsed[i] + 1; });
  }
  toggleKnown(id: string) {
    this.s.patch((c) => { c.known = c.known.includes(id) ? c.known.filter((k) => k !== id) : [...c.known, id]; });
  }
  cast(sp: Spell) {
    const max = this.s.slotsMax();
    const lv = sp.lv - 1;
    const free = max.findIndex((m, i) => i >= lv && (this.s.c()?.slotUsed[i] ?? 0) < m);
    if (free < 0) return;
    this.s.patch((c) => { c.slotUsed[free]++; if (sp.c) c.conc = sp.id; });
  }
}
