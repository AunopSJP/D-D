import { Transform, Type } from 'class-transformer';
import { IsBoolean, IsInt, IsOptional, IsString, Max, MaxLength, Min } from 'class-validator';

const toBool = ({ value }: { value: unknown }) => value === true || value === 'true' || value === '1';

export class SpellQueryDto {
  @IsOptional() @IsString() @MaxLength(60)
  q?: string;

  @IsOptional() @Type(() => Number) @IsInt() @Min(0) @Max(9)
  level?: number;

  @IsOptional() @Transform(toBool) @IsBoolean()
  concentration?: boolean;

  @IsOptional() @Transform(toBool) @IsBoolean()
  ritual?: boolean;
}
