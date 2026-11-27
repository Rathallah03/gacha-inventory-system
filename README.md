# 🎮 SEA CHAN Gacha Simulator

A Python-based Gacha & Inventory System Simulator with a GUI interface, pity system, duplicate constellation system, and save/load mechanics.

---

## 📌 Description

SEA CHAN Gacha Simulator is a gacha game simulation project developed using Python and CustomTkinter GUI.

This project recreates the core mechanics commonly found in modern gacha games, including:

- Pull system (1x & 10x)
- Pity & guaranteed system
- Featured SSR banner
- Duplicate / constellation system
- Inventory management
- Save & load progression
- Search & sorting system
- Daily reward system
- Pull history system

The project was originally developed as a terminal-based simulator and later upgraded into a full GUI-based application.

---

## 🌟 Featured Character — SEA CHAN

<p align="center">
  <img
    src="assets/SSR_Featured/sea_chan.png"
    alt="SEA CHAN — Featured SSR character artwork"
    width="420"
  />
</p>

<p align="center">
  <strong>SEA CHAN</strong><br />
  <em>Featured SSR Character</em>
</p>

---

## ✨ Features

### 🎰 Gacha System
- Pull 1x
- Pull 10x
- SSR / SR / R rarity system
- Soft pity & hard pity
- Rate ON / Rate OFF (50/50 guaranteed system)

### 🎒 Inventory System
- Character inventory management
- Duplicate detection
- Constellation system (C1, C2, etc.)
- Search character
- Sort by rarity

### 💰 Economy System
- Rupiah currency system
- Daily reward claim
- Duplicate reward compensation

### 💾 Save & Load System
- Save player progression into JSON
- Load previous progress
- Save inventory, pity state, currency, and profile

### 🖥️ GUI Interface
- Built using CustomTkinter
- Animated gacha summon
- Pull history panel
- Modern dark-themed interface

---

## 🖼️ Character Artwork Showcase

The character artwork used in the simulator is organized by rarity.

<details>
<summary><strong>R Characters</strong></summary>

<p align="center">
  <img src="assets/R_Chara/anastasia_shoal.png" alt="Anastasia Shoal" width="160" />
  <img src="assets/R_Chara/naya_eddy.png" alt="Naya Eddy" width="160" />
  <img src="assets/R_Chara/petra_rime.png" alt="Petra Rime" width="160" />
  <img src="assets/R_Chara/rinna_bloom.png" alt="Rinna Bloom" width="160" />
  <img src="assets/R_Chara/willa_crest.png" alt="Willa Crest" width="160" />
</p>

</details>

<details>
<summary><strong>SR Characters</strong></summary>

<p align="center">
  <img src="assets/SR_Chara/aldricia_fathom.png" alt="Aldricia Fathom" width="160" />
  <img src="assets/SR_Chara/corvina_glaze.png" alt="Corvina Glaze" width="160" />
  <img src="assets/SR_Chara/fiora_gulf.png" alt="Fiora Gulf" width="160" />
  <img src="assets/SR_Chara/tessa_kelp.png" alt="Tessa Kelp" width="160" />
  <img src="assets/SR_Chara/tiara_surge.png" alt="Tiara Surge" width="160" />
</p>

</details>

<details>
<summary><strong>SSR Characters</strong></summary>

<p align="center">
  <img src="assets/SSR_Chara/coralie_stream.png" alt="Coralie Stream" width="160" />
  <img src="assets/SSR_Chara/marina_frost.png" alt="Marina Frost" width="160" />
  <img src="assets/SSR_Chara/patricia_lyst.png" alt="Patricia Lyst" width="160" />
  <img src="assets/SSR_Chara/theresa.png" alt="Theresa" width="160" />
  <img src="assets/SSR_Chara/zephyr_gale.png" alt="Zephyr Gale" width="160" />
</p>

</details>

---

## 🏅 Learning & Certifications

### SEA Laboratory Study Group — Python Fundamental

<p align="center">
  <img
    src="assets/certificates/sea_lab_python_fundamental.jpg"
    alt="Certificate of Completion — SEA Laboratory Study Group, Python Fundamental"
    width="700"
  />
</p>

- **Program:** SEA Laboratory Study Group
- **Division:** Python Fundamental
- **Period:** March – May 2026
- **Institution:** Telkom University — SEA Laboratory
- **Recipient:** Raihan Athallah

---

## 🛠️ Technologies Used

- Python 3
- CustomTkinter
- Pillow (PIL)
- JSON File Handling
- Git & GitHub

---

## 👥 Team Members

- Raihan Athallah
- Justin Al Bantany
- Tabitha Joyce Kezia

---

## 📂 Project Structure

```text
gacha-inventory-system/
│
├── assets/
│   ├── Loading Pull/
│   │   ├── r-sr_pull.gif
│   │   ├── r-sr_pull.mp4
│   │   ├── ssr_pull.gif
│   │   └── ssr_pull.mp4
│   ├── R_Chara/
│   │   ├── anastasia_shoal.png
│   │   ├── naya_eddy.png
│   │   ├── petra_rime.png
│   │   ├── rinna_bloom.png
│   │   └── willa_crest.png
│   ├── SR_Chara/
│   │   ├── aldricia_fathom.png
│   │   ├── corvina_glaze.png
│   │   ├── fiora_gulf.png
│   │   ├── tessa_kelp.png
│   │   └── tiara_surge.png
│   ├── SSR_Chara/
│   │   ├── coralie_stream.png
│   │   ├── marina_frost.png
│   │   ├── patricia_lyst.png
│   │   ├── theresa.png
│   │   └── zephyr_gale.png
│   ├── SSR_Featured/
│   │   └── sea_chan.png
│   ├── certificates/
│   │   └── sea_lab_python_fundamental.jpg
│   └── seachan.png
│
├── logic/
│   ├── data.py
│   ├── gacha.py
│   ├── gui_main.py
│   ├── inventory.py
│   ├── main.py
│   ├── save_system.py
│   └── ui.py
│
├── save/
│   └── player_data.json
│
├── sound/
│   └── ssr.mp3
│
├── .gitignore
└── README.md
```
