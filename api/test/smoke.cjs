// in-process checks (no network): services + validation pipe
require('reflect-metadata');
const { ValidationPipe } = require('@nestjs/common');
const { DiceService } = require('../dist/dice/dice.service');
const { RollDto } = require('../dist/dice/dice.dto');
const { CharacterDto } = require('../dist/character/character.dto');
const { freshCharacter } = require('../dist/character/character.service');
const { GameService } = require('../dist/game/game.service');
const { SpellQueryDto } = require('../dist/game/spell-query.dto');

const pipe = new ValidationPipe({ whitelist: true, transform: true });
const v = (type, value) => pipe.transform(value, { type: 'body', metatype: type }).then(() => 'ok', (e) => 'REJECT ' + JSON.stringify(e.getResponse().message).slice(0, 90));

(async () => {
  const d = new DiceService();
  console.log('roll', JSON.stringify(d.roll({ formula: '2d6+3' })).slice(0, 120));
  const adv = d.roll({ formula: 'd20', mode: 'adv' });
  console.log('adv dropped one:', adv.dice.filter((x) => x.dropped).length === 1);
  console.log('d20 valid', await v(RollDto, { formula: 'd20' }));
  console.log('d7 invalid', await v(RollDto, { formula: 'd7' }));
  console.log('char fresh', await v(CharacterDto, freshCharacter()));
  console.log('char lv99', await v(CharacterDto, { ...freshCharacter(), lv: 99 }));
  const g = new GameService();
  console.log('cantrips', g.findSpells({ level: 0 }).length, 'search "fire"', g.findSpells({ q: 'fire' }).length, 'conc', g.findSpells({ concentration: true }).length);
  console.log('query dto', JSON.stringify(await pipe.transform({ level: '2', concentration: 'true' }, { type: 'query', metatype: SpellQueryDto })));
})();
