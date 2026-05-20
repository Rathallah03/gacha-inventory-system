# ══════════════════════════════════════════
#  SEA LABORATORY - CHARACTER POOLS
# ══════════════════════════════════════════

FEATURED_SSR = {
    "name": "SEA Chan",
    "rarity": "SSR",
}

STANDARD_SSR_POOL = [
    {"name": "Patricia Lyst",  "rarity": "SSR"},
    {"name": "Marina Frost",   "rarity": "SSR"},
    {"name": "Atlas Reef",     "rarity": "SSR"},
    {"name": "Coralie Stream", "rarity": "SSR"},
    {"name": "Zephyr Gale",    "rarity": "SSR"},
]

SR_POOL = [
    {"name": "Corvina Glaze",   "rarity": "SR"},
    {"name": "Tessa Kelp",     "rarity": "SR"},
    {"name": "Aldricia Fathom",  "rarity": "SR"},
    {"name": "Fiora Gulf",     "rarity": "SR"},
    {"name": "Tiara Surge",  "rarity": "SR"},
]

R_POOL = [
    {"name": "Anastasia Shoal",   "rarity": "R"},
    {"name": "Willa Crest",    "rarity": "R"},
    {"name": "Naya Eddy",     "rarity": "R"},
    {"name": "Petra Rime",     "rarity": "R"},
    {"name": "Rinna Bloom",    "rarity": "R"},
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