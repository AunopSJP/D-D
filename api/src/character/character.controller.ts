import { Body, Controller, Get, HttpCode, Post, Put } from '@nestjs/common';
import { CharacterDto } from './character.dto';
import { CharacterService } from './character.service';

@Controller('character')
export class CharacterController {
  constructor(private readonly characters: CharacterService) {}

  @Get()
  get() {
    return this.characters.get();
  }

  @Put()
  save(@Body() dto: CharacterDto) {
    return this.characters.save(dto);
  }

  @Post('reset')
  @HttpCode(200)
  reset() {
    return this.characters.reset();
  }
}
