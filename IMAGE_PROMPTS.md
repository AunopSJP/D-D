# Image prompts — Arnold Schnerr (normal and 6 disguises) and Pote

Make 8 pictures and save them in `images/`:

| File | Picture |
| --- | --- |
| `images/arnold.png` | Arnold, normal look |
| `images/pote.png` | Pote the Labrador |
| `images/disguise_merchant.png` | Disguise: cloth merchant |
| `images/disguise_guard.png` | Disguise: town guard |
| `images/disguise_noble.png` | Disguise: visiting noble |
| `images/disguise_priest.png` | Disguise: wandering priest |
| `images/disguise_dock.png` | Disguise: dock worker |
| `images/disguise_servant.png` | Disguise: house servant |

- **Size:** portrait, about 5:6 (e.g. 1000×1200).
- **After saving:** run `python embed_images.py`. It puts every picture it finds into the web sheet. In the sheet, the disguise view has one button per role, and each button shows its own picture. A role without a picture uses the built-in drawing. The PDF reads `images/arnold.png` and `images/pote.png` directly.
- **Matching set:** paste the **Shared style** line at the end of every prompt so all the pictures look like one set.
- **Disguises:** start each one with the **Disguise base** text, then add that role's lines. If your generator supports a reference image, use `arnold.png` as the reference so the body stays the same.

## Shared style (add to every prompt)

Painterly fantasy illustration in the style of a tabletop RPG character portrait. Warm late-afternoon light and natural colours (forest green, brown, cream, muted gold). Plain readable background, vertical composition, figure from the knees up, looking at the viewer. No text, no logo, no glowing effects, no lens flare.

## 1. Arnold — normal look (`arnold.png`)

A half-elf man in his early 20s, a travelling bard with a folk-hero feel.
- **Build:** big and bear-like (about 175 cm), broad shoulders, heavy frame, strong rather than fat.
- **Face:** wavy light-brown hair, a little messy; short trimmed beard; warm green-hazel eyes; ears slightly pointed with the tips half hidden by his hair; a friendly, confident smile.
- **Clothes:** a worn green travelling coat over a cream linen shirt, brown leather belt and bracers, a blue scarf, a brown cap with one small orange feather.
- **Gear:** a rustic wooden lute held across his chest; a rapier and a dagger on his belt; a small brass spyglass on a strap.
- **Setting:** a dirt road outside a provincial walled town at the end of the day.

Negative: extra fingers, deformed hands, slim body, plate armour, crown, modern clothes, text.

## 2. Pote (`pote.png`)

Pote is an ordinary adult golden-brown Labrador Retriever: athletic, short shiny coat, bright clever eyes, tongue slightly out.

- **Pose:** his signature pose. He stands up on his hind legs with his front paws lifted, head tilted, looking up at the sky as if he hears music no one else can.
- **Collar:** a simple green neckerchief with a small brass tag.
- **Setting:** the same road and light as picture 1. Arnold's lute leans against a fence post in the background.
- Pote has no magic, armour or glow; he is just a very good dog.

Negative: wolf features, extra legs, human hands, saddle, armour, glowing eyes, text.

## 3. Disguises

### Disguise base (start every disguise prompt with this)

The same big, broad, heavy-framed man as in the reference picture (about 175 cm), now under the Disguise Self spell. His face, hair, clothes and gear are a perfect illusion with no visible magic. He keeps the same height and body shape, because the spell cannot change his body.

Negative (all disguises): glowing aura, sparkles, mask, half-transformed face, slim body, different body shape, pointed ears, lute, text.

### 3a. Cloth merchant (`disguise_merchant.png`)
For slipping through a town gate or walking a market and listening for rumours.
- **Looks:** human, about 45; dark hair with grey at the temples, combed flat; clean-shaven; plain brown eyes; a polite, slightly tired expression.
- **Clothes:** a plain undyed wool tunic, a grey hooded cloak, a cloth satchel.
- **Gear:** a bolt of cloth under one arm and a short walking stick.
- **Detail:** a golden-brown Labrador sits at his feet, looking up and wagging. The dog is not disguised, which is the one clue that it is really Arnold.
- **Setting:** a busy market street.

### 3b. Town guard (`disguise_guard.png`)
For getting into restricted areas, barracks or a jail, or telling people to move along.
- **Looks:** human, about 35; thick dark moustache, stubble, a bored, stern face.
- **Clothes:** an open-faced iron helmet; chain shirt under a tabard with a simple town crest (a gold tower on green).
- **Gear:** a spear held upright, a short sword on the belt.
- **Setting:** beside a town gate with a wooden barrier.

### 3c. Visiting noble (`disguise_noble.png`)
For high-society parties, an audience with the lord, or bargaining with rich merchants.
- **Looks:** human, about 40; dark-blond hair combed back; neatly trimmed moustache and pointed beard; a cool, slightly bored look.
- **Clothes:** a deep-red velvet doublet with gold buttons, a short black cape over one shoulder, a gold chain, a signet ring.
- **Gear:** a slim cane with a silver top.
- **Setting:** a candle-lit hall with tapestries.

### 3d. Wandering priest (`disguise_priest.png`)
For temples, houses of healing, or villages that distrust strangers.
- **Looks:** human, about 55; shaved head; short grey beard; calm, kind eyes.
- **Clothes:** a plain brown cotton robe tied with a rope, sandals.
- **Gear:** a wooden holy symbol (a simple sun disc) on a cord, a travel staff, a small prayer book.
- **Setting:** the steps of a small stone village temple.

### 3e. Dock worker (`disguise_dock.png`)
For harbour districts, workers' taverns, or hunting for smugglers and underworld news.
- **Looks:** human, about 30; sun-darkened skin; messy black hair under a head cloth; thick black beard; a rough, cheerful grin.
- **Clothes:** a torn sleeveless shirt, canvas trousers, bare forearms.
- **Gear:** a coil of rope over one shoulder, a cargo hook on the belt.
- **Setting:** a wooden dock with crates and a ship's mast behind him.

### 3f. House servant (`disguise_servant.png`)
For eavesdropping in a manor, at a party or at an inn, or for delivering letters.
- **Looks:** human, about 25; short tidy brown hair; clean-shaven; a modest, lowered gaze.
- **Clothes:** a navy waistcoat over a white shirt, a long white apron.
- **Gear:** a silver tray with two wine cups.
- **Setting:** a manor kitchen corridor.

## ภาษาไทย (ย่อ)

ใช้ท้ายทุกภาพ: ภาพวาดแฟนตาซีสไตล์การ์ดตัวละคร TRPG แสงเย็นอบอุ่น สีธรรมชาติ ฉากหลังเรียบ ไม่มีตัวหนังสือ ไม่มีแสงเรืองเวท

- **อาร์โนลด์ปกติ:**
  - ฮาล์ฟเอลฟ์รูปร่างหมีใหญ่
  - ผมน้ำตาลอ่อนหยักศก หนวดเคราสั้น ปลายหูแหลม
  - เสื้อคลุมเขียว ผ้าพันคอน้ำเงิน หมวกขนนกส้ม
  - ถือพิณลูท
  - ฉากถนนหน้าเมืองตอนเย็น
- **โปเต้:**
  - ลาบราดอร์สีน้ำตาลทอง ผ้าพันคอเขียว
  - ยืนสองขา เอียงหัวมองฟ้าเหมือนได้ยินเพลง
- **ทุกภาพปลอมตัว:** ชายรูปร่างใหญ่เท่าเดิม (เวทเปลี่ยนรูปร่างไม่ได้) หน้าและชุดเป็นภาพลวงที่เนียนสนิท หูกลม ไม่มีพิณ
  - **พ่อค้าผ้า:** อายุ 45 ผมดำแซมเทา โกนหนวด เสื้อขนแกะ ผ้าคลุมเทา ถือม้วนผ้า โปเต้นั่งข้างเท้า (เบาะแสเดียว) ฉากตลาด
  - **ทหารยาม:** หนวดดก หมวกเหล็ก เกราะโซ่ใต้เสื้อตราหอคอยทองบนพื้นเขียว ถือหอก ฉากประตูเมือง
  - **ขุนนาง:** ผมบลอนด์เข้มหวีเรียบ เคราแหลม เสื้อกำมะหยี่แดงเข้ม สร้อยทอง ไม้เท้าหัวเงิน ฉากห้องโถงแสงเทียน
  - **นักบวช:** หัวโล้น เคราเทา จีวรน้ำตาลคาดเชือก สัญลักษณ์ดวงอาทิตย์ไม้ ฉากบันไดวัดหิน
  - **กรรมกรท่าเรือ:** ผิวคล้ำแดด โพกผ้า เคราดำครึ้ม เสื้อกล้ามขาด เชือกพาดไหล่ ฉากท่าเรือ
  - **คนรับใช้:** ผมสั้นเรียบร้อย โกนหนวด เสื้อกั๊กกรมท่า ผ้ากันเปื้อนขาว ถือถาดเงิน ฉากทางเดินครัวคฤหาสน์

**Rules note:** Disguise Self (PHB p.233) is a visual illusion only.
- **Can change:** Arnold can look up to 1 ft taller or shorter, and thinner or heavier.
- **Cannot change:** his body type or his voice.
- **Gear:** the illusion only hides what he carries. The guard's chain shirt gives no extra AC, and the noble's ring has no real crest.
- **Why every picture keeps the big build:** so the players can see it is the same person.
