# Suma al catálogo objetos mágicos del DMG que NO están en el SRD 5.1 (resumen propio, en español).
# Uso: python3 tools/catalog-extra.py   (es idempotente; volver a correrlo tras build-catalog.py)
import json, os
P = os.path.join(os.path.dirname(__file__), "..", "mesa", "catalog.json")
W, A, R, S, WD, RG, WP, SH = "Wondrous Items", "Armor", "Rod", "Staff", "Wand", "Ring", "Weapon", "Armor"
# (nombre, categoría, rareza, attunement, tipo en español, resumen, ícono)
X = [
 ("Sending Stones", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Vienen de a pares. Con una acción, tocás una y lanzás Sending hacia quien tenga la otra, a cualquier distancia en el mismo plano. Después no se pueden usar hasta el próximo amanecer.", "gem-pendant"),
 ("Alchemy Jug", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Jarra que, con una acción, produce el líquido que nombres (agua, vino, aceite, ácido, veneno básico, etc.). Hay un tope diario de cantidad por tipo de líquido; si la dejás de usar, se reinicia al amanecer.", "water-flask"),
 ("Arrow-Catching Shield", SH, "Rare", 1, "Armadura (escudo), rara (requiere attunement)", "+2 AC contra ataques a distancia. Además, cuando un ataque a distancia apunta a alguien a 5 ft o menos de vos, con una reacción te volvés vos el objetivo.", "round-shield"),
 ("Brooch of Shielding", W, "Uncommon", 1, "Objeto maravilloso, poco común (requiere attunement)", "Resistencia al daño de fuerza e inmunidad a Magic Missile.", "gem-pendant"),
 ("Cap of Water Breathing", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Mientras lo llevás puesto, respirás bajo el agua.", "visored-helm"),
 ("Dragon Scale Mail", A, "Very rare", 1, "Armadura, muy rara (requiere attunement)", "Armadura de escamas de un dragón: +1 AC, ventaja en saves contra el aliento y el Frightful Presence de dragones, resistencia a un tipo de daño según el color, y una vez al día detectás dragones cercanos.", "chest-armor"),
 ("Dwarven Plate", A, "Very rare", 0, "Armadura (plate), muy rara", "Plate con +2 AC. Si algo te empuja, tira o derriba, el movimiento forzado se reduce hasta 10 ft.", "chest-armor"),
 ("Eversmoking Bottle", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Al destaparla con una acción, echa humo espeso que oscurece una zona de 60 ft de radio. Se cierra de nuevo con una acción.", "water-flask"),
 ("Handy Haversack", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Mochila con espacio extradimensional (bolsillos laterales chicos y un compartimento central grande) que pesa casi nada. Sacar un objeto cuesta una acción y siempre aparece arriba.", "backpack"),
 ("Horseshoes of Speed", W, "Rare", 0, "Objeto maravilloso, raro", "Juego de cuatro herraduras: el caballo gana +30 ft de velocidad mientras las lleva puestas.", "horse-head"),
 ("Iron Bands of Binding", W, "Rare", 0, "Objeto maravilloso, raro", "Esfera de hierro. Con una acción la arrojás contra una criatura Large o menor a 60 ft: si acierta, queda atada (restrained) hasta que la liberes o logre soltarse. Una vez por amanecer.", "chest"),
 ("Necklace of Adaptation", W, "Uncommon", 1, "Objeto maravilloso, poco común (requiere attunement)", "Podés respirar en cualquier entorno y tenés ventaja en saves contra gases y vapores dañinos.", "gem-pendant"),
 ("Necklace of Fireballs", W, "Rare", 0, "Objeto maravilloso, raro", "Collar con cuentas. Con una acción arrojás una cuenta a 60 ft y explota como Fireball (save DEX CD 15). Las cuentas restantes explotan juntas si el collar se quema o recibe daño de fuego.", "gem-pendant"),
 ("Necklace of Prayer Beads", W, "Rare", 1, "Objeto maravilloso, raro (attunement de cleric, druid o paladin)", "Cuentas especiales (Blessing, Curing, Favor, Smiting, Summons, Wind Walking). Cada una lanza el spell correspondiente con una acción bonus, una vez por amanecer.", "gem-pendant"),
 ("Oathbow", WP, "Very rare", 1, "Arma (arco largo), muy rara (requiere attunement)", "Al jurar \"muerte a mis enemigos\" contra un objetivo, tenés ventaja contra él y +3d6 de daño; mientras no lo mates, sufrís desventaja con todas las otras armas.", "bow-arrow"),
 ("Ring of Evasion", RG, "Rare", 1, "Anillo, raro (requiere attunement)", "3 cargas. Cuando fallás un save de DEX, gastás una carga con una reacción y lo pasás. Recupera 1d3 cargas al amanecer.", "ring"),
 ("Ring of Free Action", RG, "Rare", 1, "Anillo, raro (requiere attunement)", "El terreno difícil no te cuesta movimiento extra, y la magia no puede reducir tu velocidad ni paralizarte o inmovilizarte.", "ring"),
 ("Ring of Invisibility", RG, "Legendary", 1, "Anillo, legendario (requiere attunement)", "Con una acción te volvés invisible hasta que te lo saques, lo cortes con una acción o ataques o lanzás un spell.", "ring"),
 ("Rod of Alertness", R, "Very rare", 1, "Vara, muy rara (requiere attunement)", "Ventaja en Perception y en iniciativa. Con una acción lanza Detect Evil and Good, Detect Magic, Detect Poison and Disease o See Invisibility, y cura la ceguera de quien la sostiene. Tiene otros usos con cargas.", "wizard-staff"),
 ("Robe of Eyes", W, "Rare", 1, "Objeto maravilloso, raro (requiere attunement)", "Ves en todas las direcciones: ventaja en Perception basada en la vista, darkvision 120 ft y ves invisibles y el Plano Etéreo.", "cape"),
 ("Slippers of Spider Climbing", W, "Uncommon", 1, "Objeto maravilloso, poco común (requiere attunement)", "Trepás superficies difíciles, incluso cabeza abajo en techos, con la mano libre y a tu velocidad de caminar.", "leather-boot"),
 ("Staff of the Python", S, "Uncommon", 1, "Bastón, poco común (attunement de cleric, druid o warlock)", "Con una acción lo arrojás y se vuelve una giant constrictor snake obediente; volvés a tomarlo con una acción bonus junto a la serpiente.", "wizard-staff"),
 ("Staff of Thunder and Lightning", S, "Very rare", 1, "Bastón, muy raro (requiere attunement)", "Es un bastón +2; da usos separados de rayo, trueno, relámpago y trueno ensordecedor, cada uno una vez al día. Algunos usos tienen cargas propias.", "wizard-staff"),
 ("Sun Blade", WP, "Rare", 1, "Arma (longsword), rara (requiere attunement)", "Empuñadura sin hoja: al activarla aparece una hoja de luz solar. Es +2, hace daño radiante (+1d8 contra undead), da luz y se maneja como espada de finesse.", "broadsword"),
 ("Wand of Web", WD, "Uncommon", 1, "Varita, poco común (attunement de spellcaster)", "7 cargas. Gastás 1 para lanzar Web (CD 15). Recupera 1d6+1 al amanecer; si gastás la última, tirás 1: se destruye.", "crystal-wand"),
 ("Weapon of Warning", WP, "Uncommon", 1, "Arma (cualquiera), poco común (requiere attunement)", "Te avisa del peligro: ventaja en iniciativa y no podés ser sorprendido mientras estés a su alcance, ni siquiera dormido.", "broadsword"),
 ("Wings of Flying", W, "Rare", 1, "Objeto maravilloso, raro (requiere attunement)", "Capa que con una acción se vuelve un par de alas: velocidad de vuelo 60 ft por hasta 1 hora. Después, 1d12 horas sin usarla.", "angel-wings"),
 ("Vicious Weapon", WP, "Rare", 0, "Arma (cualquiera), rara", "Cuando sacás 20 natural en el ataque, el golpe hace 2d6 de daño extra del mismo tipo.", "broadsword"),
 ("Medallion of Thoughts", W, "Uncommon", 1, "Objeto maravilloso, poco común (requiere attunement)", "3 cargas. Gastás 1 para lanzar Detect Thoughts (CD 13). Recupera 1d3 al amanecer.", "gem-pendant"),
 ("Elemental Gem", W, "Uncommon", 0, "Objeto maravilloso, poco común", "Al romper la gema con una acción, invocás un elemental del tipo que corresponde a su color (aire, tierra, fuego o agua); te obedece mientras lo concentrás y la gema se destruye.", "gem-pendant"),
]
d = json.load(open(P, encoding="utf-8"))
nombres = {x[0] for x in d["m"]}
nuevos = [[n, c, r, a, t + "\n" + s + " (No está en el SRD: resumen propio; mirá el DMG para el texto exacto.)", ic] for n, c, r, a, t, s, ic in X if n not in nombres]
d["m"] = sorted(d["m"] + nuevos, key=lambda x: x[0].lower())
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("sumados", len(nuevos), "de", len(X), "· total", len(d["m"]))
