import { Type } from 'class-transformer';
import {
  ArrayMaxSize, IsArray, IsBoolean, IsIn, IsInt, IsObject, IsOptional, IsString, Max, MaxLength, Min, ValidateNested,
} from 'class-validator';

export class AbilitiesDto {
  @IsInt() @Min(1) @Max(30) STR!: number;
  @IsInt() @Min(1) @Max(30) DEX!: number;
  @IsInt() @Min(1) @Max(30) CON!: number;
  @IsInt() @Min(1) @Max(30) INT!: number;
  @IsInt() @Min(1) @Max(30) WIS!: number;
  @IsInt() @Min(1) @Max(30) CHA!: number;
}

export class CoinsDto {
  @IsInt() @Min(0) cp!: number;
  @IsInt() @Min(0) sp!: number;
  @IsInt() @Min(0) ep!: number;
  @IsInt() @Min(0) gp!: number;
  @IsInt() @Min(0) pp!: number;
}

export class ItemDto {
  @IsString() @MaxLength(80) n!: string;
  @IsInt() @Min(0) @Max(999) q!: number;
  @IsString() @MaxLength(400) t!: string;
}

export class CharacterDto {
  @IsInt() @Min(1) @Max(20) lv!: number;
  @ValidateNested() @Type(() => AbilitiesDto) abil!: AbilitiesDto;
  @IsInt() @Min(0) hp!: number;
  @IsInt() @Min(0) temp!: number;
  @IsInt() @Min(0) hdUsed!: number;
  @IsInt() @Min(0) biUsed!: number;
  @IsInt() @Min(0) @Max(3) luckUsed!: number;
  @IsArray() @ArrayMaxSize(9) @IsInt({ each: true }) @Min(0, { each: true }) slotUsed!: number[];
  @IsObject() prof!: Record<string, number>;
  @IsArray() @ArrayMaxSize(120) @IsString({ each: true }) known!: string[];
  @IsOptional() @IsString() conc!: string | null;
  @IsInt() @Min(0) @Max(3) dsS!: number;
  @IsInt() @Min(0) @Max(3) dsF!: number;
  @IsIn(['none', 'padded', 'leather', 'studded']) armor!: string;
  @IsObject() cond!: Record<string, boolean>;
  @IsInt() @Min(0) @Max(6) exh!: number;
  @IsBoolean() combat!: boolean;
  @ValidateNested() @Type(() => CoinsDto) coins!: CoinsDto;
  @IsArray() @ArrayMaxSize(200) @ValidateNested({ each: true }) @Type(() => ItemDto) inv!: ItemDto[];
  @IsString() @MaxLength(10000) notes!: string;
  @IsIn(['arnold', 'disguise', 'pote']) view!: string;
  @IsInt() @Min(0) @Max(50) petHp!: number;
}
