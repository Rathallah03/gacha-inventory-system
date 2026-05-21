from pathlib import Path

import customtkinter as ctk
from PIL import Image

import gacha


# =========================
# PATH
# =========================

CURRENT_DIR = Path(__file__).parent
BASE_DIR = CURRENT_DIR.parent

IMAGE_PATH = BASE_DIR / "assets" / "SSR_Featured" / "sea_chan.png"


# =========================
# WINDOW
# =========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("SEA CHAN Gacha Simulator")
app.geometry("900x600")


# =========================
# TITLE
# =========================

title = ctk.CTkLabel(
    app,
    text="🌟 FEATURED SSR : SEA CHAN 🌟",
    font=("Arial", 24, "bold")
)

title.pack(pady=20)


# =========================
# LOAD IMAGE
# =========================

image = ctk.CTkImage(
    light_image=Image.open(IMAGE_PATH),
    dark_image=Image.open(IMAGE_PATH),
    size=(300, 300)
)

image_label = ctk.CTkLabel(
    app,
    image=image,
    text=""
)

image_label.pack(pady=10)


# =========================
# BUTTON FRAME
# =========================

button_frame = ctk.CTkFrame(app)

button_frame.pack(pady=20)


# =========================
# BUTTONS
# =========================
def pull_one():

    # ambil character dari sistem gacha
    character = gacha.pull_once()

    # ambil data character
    char_name = character["name"]
    char_rarity = character["rarity"]
    char_image = BASE_DIR / character["image"]

    # update title
    title.configure(
        text=f"✨ {char_rarity} : {char_name} ✨"
    )

    # load gambar baru
    new_image = ctk.CTkImage(
        light_image=Image.open(char_image),
        dark_image=Image.open(char_image),
        size=(300, 300)
    )

    # update image label
    image_label.configure(
        image=new_image
    )

    # IMPORTANT:
    # simpan reference image
    image_label.image = new_image
    

pull_one_button = ctk.CTkButton(
    button_frame,
    text="Pull 1x",
    command=pull_one
)

pull_one_button.grid(row=0, column=0, padx=10)


pull_ten_button = ctk.CTkButton(
    button_frame,
    text="Pull 10x"
)

pull_ten_button.grid(row=0, column=1, padx=10)

# =========================
# RUN
# =========================

app.mainloop()