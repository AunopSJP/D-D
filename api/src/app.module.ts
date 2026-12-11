import { Module } from '@nestjs/common';
import { CharacterModule } from './character/character.module';
import { DiceModule } from './dice/dice.module';
import { GameModule } from './game/game.module';

@Module({ imports: [GameModule, DiceModule, CharacterModule] })
export class AppModule {}
