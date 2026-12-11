import { Controller, Get, Query } from '@nestjs/common';
import { SpellQueryDto } from './spell-query.dto';
import { GameService } from './game.service';

@Controller()
export class GameController {
  constructor(private readonly game: GameService) {}

  @Get('meta')
  meta() {
    return this.game.meta();
  }

  @Get('spells')
  spells(@Query() query: SpellQueryDto) {
    return this.game.findSpells(query);
  }
}
