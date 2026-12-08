#!/usr/bin/env python3
"""Genera mesa/catalog.json a partir del SRD 5.1 (5e-bits/5e-database, CC BY 4.0) y los íconos de game-icons.net (CC BY 3.0).
Uso: python3 tools/build-catalog.py <ruta 5e-database/src/2014/en> <ruta game-icons/icons> <salida catalog.json>"""
import json, re, sys, glob, os
SRD, GI, OUT = sys.argv[1:4]
# regla (regex sobre el nombre, en orden) -> ícono de game-icons
R = [
 (r"potion|philter|oil of|antitoxin|elixir|ointment|universal solvent|sovereign glue", "magic-potion"),
 (r"spell scroll|scroll", "scroll-unfurled"),
 (r"^wand|wand of", "crystal-wand"), (r"staff|quarterstaff|rod of|^rod|club|^wand", "wizard-staff"),
 (r"\bring\b", "ring"), (r"amulet|necklace|periapt|medallion|talisman|brooch|scarab|pendant", "gem-pendant"),
 (r"bag of|haversack|backpack|pouch|sack|quiver|portable hole", "backpack"), (r"efficient quiver|quiver", "quiver"),
 (r"boots|slippers|horseshoes|shoes", "leather-boot"), (r"cloak|cape|mantle|robe", "cape"),
 (r"gloves|gauntlet|bracers", "gauntlet"), (r"belt", "belt-armor"),
 (r"helm|hat of|circlet|crown|headband|cap\b", "visored-helm"), (r"goggles|eyes of|lenses|glasses", "sunglasses"),
 (r"shield", "round-shield"),
 (r"plate|splint|banded|half plate", "chest-armor"), (r"chain mail|chain shirt|scale mail|ring mail|breastplate|mithral|elven chain|dragon scale|armor|demon", "breastplate"),
 (r"leather|padded|hide", "leather-armor"),
 (r"crystal ball|orb|sphere|gem|stone|ioun|pearl|bead|cube|jewel|diamond|ruby|emerald|sapphire", "crystal-ball"),
 (r"book|tome|manual|deck|spellbook|journal", "spell-book"), (r"horn|trumpet|bugle|pipes|chime", "hunting-horn"),
 (r"lyre|lute|flute|drum|viol|dulcimer|shawm|musical", "lyre"),
 (r"rope|chain\b|manacle|shackle|net\b", "rope-coil"), (r"torch|candle|lantern|lamp|brazier|censer", "torch"),
 (r"boat|ship|galley|raft|canoe|sailing|longship|keelboat|rowboat", "sailboat"), (r"horse|mule|pony|camel|elephant|donkey|warhorse|mastiff|steed|saddle|riding", "horse-head"),
 (r"carriage|cart|wagon|chariot|sled|sledge", "chest"),
 (r"arrow|bolt|bullet|dart|needle|ammunition|blowgun", "arrow-flights"), (r"longbow|shortbow|bow\b", "bow-arrow"), (r"crossbow", "crossbow"),
 (r"dagger|knife|dirk|sickle|blade of|kukri", "curvy-knife"), (r"greataxe|battleaxe|handaxe|axe|berserker", "battle-axe"),
 (r"warhammer|maul|hammer|mace|morningstar|flail|club\b", "thor-hammer"), (r"spear|lance|javelin|pike|halberd|glaive|trident|harpoon", "trident"),
 (r"whip", "whip"), (r"sword|scimitar|rapier|blade|sabre|saber|luck blade|vorpal|defender|frost brand|sun blade|holy avenger", "broadsword"),
 (r"pickaxe|pick\b|shovel|crowbar|hammer\b|tools|kit\b|forgery|thieves|lock", "crowbar"),
 (r"lock|key|manacle", "padlock"), (r"holy symbol|amulet", "holy-symbol"), (r"mirror|crystal|glass", "crystal-ball"),
 (r"ration|food|bread|meat|wine|ale|waterskin|flask|jug|bottle|vial|barrel|tankard|mug", "water-flask"),
 (r"tent|bedroll|blanket|clothes|costume|robes", "camping-tent"), (r"book|paper|parchment|ink|quill|map|scroll case|sealing", "quill-ink"),
 (r"pen|ink", "quill-ink"), (r"ball bearing|caltrops|trap|snare", "bear-trap"), (r"bell|whistle|alarm", "bell"),
 (r"feather|figurine|wings|wind fan|broom|carpet", "angel-wings"), (r"dust|smoke|incense", "dust-cloud"),
 (r"efreeti|ioun|elemental|well of|apparatus|cubic gate|instant fortress|folding boat", "magic-swirl"),
]
FALL = {"Wondrous Items": "sparkles", "Potion": "magic-potion", "Ring": "ring", "Weapon": "broadsword", "Armor": "breastplate", "Wand": "crystal-wand", "Staff": "wizard-staff", "Scroll": "scroll-unfurled", "Rod": "wizard-staff", "Ammunition": "arrow-flights",
        "Adventuring Gear": "backpack", "Mounts and Vehicles": "horse-head", "Tools": "crowbar"}
def find(stem):
    f = glob.glob(os.path.join(GI, "*", stem + ".svg")); return f[0] if f else None
def pick(name, cat):
    n = name.lower()
    for rx, ic in R:
        if re.search(rx, n) and find(ic): return ic
    return FALL.get(cat, "sparkles")
ICONS = {}
def icon(stem):
    if stem not in ICONS:
        s = open(find(stem), encoding="utf-8").read()
        ds = re.findall(r'<path[^>]* d="([^"]+)"', s)
        ICONS[stem] = " ".join(d for d in ds if d.strip() != "M0 0h512v512H0z")
    return stem
mi = json.load(open(SRD + "/5e-SRD-Magic-Items.json")); eq = json.load(open(SRD + "/5e-SRD-Equipment.json"))
M = []
for x in mi:
    d = "\n".join(x["desc"]); att = "requires attunement" in x["desc"][0].lower() if x["desc"] else False
    M.append([x["name"], x["equipment_category"]["name"], x["rarity"]["name"], 1 if att else 0, d, icon(pick(x["name"], x["equipment_category"]["name"]))])
def cost(x): c = x.get("cost"); return "%s %s" % (c["quantity"], c["unit"]) if c else ""
E_ = []
for x in eq:
    cat = x["equipment_category"]["name"]; sub = x.get("category_range") or x.get("armor_category") or x.get("gear_category", {}).get("name") or x.get("tool_category") or x.get("vehicle_category") or ""
    st = []
    if x.get("damage"):
        st.append("%s %s%s" % (x["damage"]["damage_dice"], x["damage"]["damage_type"]["name"].lower(), " (%s two-handed)" % x["two_handed_damage"]["damage_dice"] if x.get("two_handed_damage") else ""))
    if x.get("armor_class"):
        a = x["armor_class"]; st.append("AC %s%s%s" % (a["base"], " + Dex" if a.get("dex_bonus") and not a.get("max_bonus") else (" + Dex (max %s)" % a["max_bonus"] if a.get("max_bonus") else ""), ""))
        if x.get("str_minimum"): st.append("Str %s" % x["str_minimum"])
        if x.get("stealth_disadvantage"): st.append("Stealth disadvantage")
    if x.get("properties"):
        p = ", ".join(q["name"] for q in x["properties"])
        if x.get("range") and x["range"].get("long"): p += " (range %s/%s)" % (x["range"]["normal"], x["range"]["long"])
        elif x.get("throw_range"): p += " (range %s/%s)" % (x["throw_range"]["normal"], x["throw_range"]["long"])
        st.append(p)
    if x.get("speed"): st.append("Speed %s %s" % (x["speed"]["quantity"], x["speed"]["unit"]))
    if x.get("capacity"): st.append("Capacity %s" % x["capacity"])
    d = "\n".join(x.get("desc", []))
    if x.get("contents"): d = (d + "\n" if d else "") + "Contains: " + ", ".join("%s×%s" % (c["quantity"], c["item"]["name"]) for c in x["contents"])
    E_.append([x["name"], cat, sub, cost(x), ("%s lb." % x["weight"]) if x.get("weight") else "", " · ".join(st), d, icon(pick(x["name"], cat))])
json.dump({"i": ICONS, "m": M, "e": E_}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(M), len(E_), len(ICONS), os.path.getsize(OUT))
