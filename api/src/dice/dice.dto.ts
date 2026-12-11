import { IsIn, IsOptional, IsString, Matches } from 'class-validator';

export class RollDto {
  /** e.g. "d20", "2d6+3", "4d6-1" */
  @IsString()
  @Matches(/^\d{0,2}d(4|6|8|10|12|20|100)([+-]\d{1,3})?$/i, { message: 'formula must look like 2d6+3' })
  formula!: string;

  @IsOptional() @IsIn(['normal', 'adv', 'dis'])
  mode?: 'normal' | 'adv' | 'dis';
}
