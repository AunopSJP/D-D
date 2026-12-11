import { Body, Controller, HttpCode, Post } from '@nestjs/common';
import { RollDto } from './dice.dto';
import { DiceService } from './dice.service';

@Controller('dice')
export class DiceController {
  constructor(private readonly dice: DiceService) {}

  @Post('roll')
  @HttpCode(200)
  roll(@Body() dto: RollDto) {
    return this.dice.roll(dto);
  }
}
