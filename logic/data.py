# ══════════════════════════════════════════
#  SEA LABORATORY - CHARACTER POOLS
# ══════════════════════════════════════════

FEATURED_SSR = {
    "name": "SEA Chan",
    "rarity": "SSR",
    "image": "assets/SSR_Featured/sea_chan.png"
}

STANDARD_SSR_POOL = [
    {"name": "Patricia Lyst",  "rarity": "SSR", "image": "assets/SSR_Chara/patricia_lyst.png"},
    {"name": "Marina Frost",   "rarity": "SSR", "image": "assets/SSR_Chara/marina_frost.png"},
    {"name": "Theresa",     "rarity": "SSR", "image": "assets/SSR_Chara/theresa.png"}, 
    {"name": "Coralie Stream", "rarity": "SSR", "image": "assets/SSR_Chara/coralie_stream.png"},
    {"name": "Zephyr Gale",    "rarity": "SSR", "image": "assets/SSR_Chara/zephyr_gale.png"},
]

SR_POOL = [
    {"name": "Corvina Glaze",   "rarity": "SR", "image": "assets/SR_Chara/corvina_glaze.png"},
    {"name": "Tessa Kelp",     "rarity": "SR", "image": "assets/SR_Chara/tessa_kelp.png"},
    {"name": "Aldricia Fathom",  "rarity": "SR", "image": "assets/SR_Chara/aldricia_fathom.png"},
    {"name": "Fiora Gulf",     "rarity": "SR", "image": "assets/SR_Chara/fiora_gulf.png"},
    {"name": "Tiara Surge",  "rarity": "SR", "image": "assets/SR_Chara/tiara_surge.png"},
]

R_POOL = [
    {"name": "Anastasia Shoal",   "rarity": "R", "image": "assets/R_Chara/anastasia_shoal.png"},
    {"name": "Willa Crest",    "rarity": "R", "image": "assets/R_Chara/willa_crest.png"},
    {"name": "Naya Eddy",     "rarity": "R", "image": "assets/R_Chara/naya_eddy.png"},
    {"name": "Petra Rime",     "rarity": "R", "image": "assets/R_Chara/petra_rime.png"},
    {"name": "Rinna Bloom",    "rarity": "R", "image": "assets/R_Chara/rinna_bloom.png"},
]

# ══════════════════════════════════════════
#  RARITY & ELEMENT CONFIG
# ══════════════════════════════════════════

RARITY_DISPLAY = {
    "SSR": "✦ SSR ✦",
    "SR":  "★ SR ★",
    "R":   "◆ R ◆",
}

RARITY_RANK = {"SSR": 3, "SR": 2, "R": 1}  # Untuk sorting

BASE_SSR_RATE  = 0.005   # 0.5%
BASE_SR_RATE   = 0.051   # 5.1%
SOFT_PITY_START = 74
HARD_PITY       = 90

# 50/50 config
FIFTYFIFTY_SR_START = 9   # SR guaranteed every 10 pulls (soft)
HARD_PITY_SR        = 10  # SR guaranteed at pull 10