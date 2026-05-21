from pathlib import Path

import customtkinter as ctk
from PIL import Image, ImageTk, ImageSequence

from tkinter import messagebox

import save_system
import inventory
import gacha


# =========================
# PATH
# =========================

CURRENT_DIR = Path(__file__).parent
BASE_DIR = CURRENT_DIR.parent

IMAGE_PATH = BASE_DIR / "assets" / "SSR_Featured" / "sea_chan.png"
R_SR_GIF = BASE_DIR / "assets" / "Loading Pull" / "r-sr_pull.gif"

SSR_GIF = BASE_DIR / "assets" / "Loading Pull" / "ssr_pull.gif"


# =========================
# WINDOW
# =========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

# ==================================
# START SCREEN
# ==================================

def show_start_screen():

    start_window = ctk.CTkFrame(app)
    start_window.pack(expand=True, fill="both")

    # TITLE
    title = ctk.CTkLabel(
        start_window,
        text="✨ SEA CHAN GACHA ✨",
        font=("Arial", 32, "bold")
    )
    title.pack(pady=40)

    subtitle = ctk.CTkLabel(
        start_window,
        text="LIMITED BANNER SIMULATOR",
        font=("Arial", 18)
    )
    subtitle.pack(pady=10)

    # NEW GAME BUTTON
    new_game_btn = ctk.CTkButton(
        start_window,
        text="New Game",
        width=200,
        height=45,
        command=lambda: start_new_game(start_window)
    )
    new_game_btn.pack(pady=20)

    # LOAD BUTTON
    load_btn = ctk.CTkButton(
        start_window,
        text="Load Save",
        width=200,
        height=45,
        command=lambda: load_existing_game(start_window)
    )
    load_btn.pack(pady=10)
    
def start_new_game(start_window):

    global rupiah

    start_window.destroy()

    rupiah = 6400

    build_main_ui()
    
def load_existing_game(start_window):

    start_window.destroy()

    build_main_ui()

    load_data()

app.title("SEA CHAN Gacha Simulator")
app.geometry("900x600")


# =========================
# PLAYER DATA
# =========================

rupiah = 6400

def build_main_ui():

    global main_frame
    global title
    global player_info
    global image_label
    global button_frame
    main_frame = ctk.CTkFrame(app)
    main_frame.pack(expand=True, fill="both")
    # =========================
    # TITLE
    # =========================

    title = ctk.CTkLabel(
        main_frame,
        text="🌟 FEATURED SSR : SEA CHAN 🌟",
        font=("Arial", 24, "bold")
    )

    title.pack(pady=20)

    player_info = ctk.CTkLabel(
        main_frame,
        text=f"💵 Rupiah : {rupiah}    🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90",
        font=("Arial", 16)
    )

    player_info.pack(pady=5)

    # =========================
    # BUTTON FRAME
    # =========================

    button_frame = ctk.CTkFrame(main_frame)

    button_frame.pack(pady=20)

    # =========================
    # BUTTONS
    # =========================

    pull_one_button = ctk.CTkButton(
        button_frame,
        text="Pull 1x",
        command=pull_one
    )

    pull_one_button.grid(row=0, column=0, padx=10)


    pull_ten_button = ctk.CTkButton(
        button_frame,
        text="Pull 10x",
        command=pull_ten
    )

    pull_ten_button.grid(row=0, column=1, padx=10)

    inventory_button = ctk.CTkButton(
        button_frame,
        text="Inventory",
        command=show_inventory
    )

    inventory_button.grid(
        row=0,
        column=2,
        padx=10
    )

    save_button = ctk.CTkButton(
        button_frame,
        text="Save Data",
        command=save_data
    )

    save_button.grid(
        row=0,
        column=3,
        padx=10
    )

    load_button = ctk.CTkButton(
        button_frame,
        text="Load Data",
        command=start_from_load
    )

    load_button.grid(
        row=0,
        column=4,
        padx=10
    )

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
# BUTTONS
# =========================

def play_gif(gif_path):

    gif_window = ctk.CTkToplevel(app)

    gif_window.attributes("-fullscreen", True)
    gif_window.title("Gacha Animation")

    gif_label = ctk.CTkLabel(
        gif_window,
        text=""
    )

    gif_label.pack(expand=True)

    gif = Image.open(gif_path)

    frames = []

    for frame in ImageSequence.Iterator(gif):

        frame = frame.resize((1920, 1080))

        frames.append(
            ImageTk.PhotoImage(frame)
        )

    def update(index):

        frame = frames[index]

        gif_label.configure(image=frame)

        index += 1

        if index < len(frames):

            gif_window.after(
                50,
                update,
                index
            )

        else:

            gif_window.destroy()

    update(0)

    gif_window.grab_set()

    app.wait_window(gif_window)
    
def start_from_load():

    load_data()

    main_frame.destroy()

    build_main_ui()

def save_data():

    save_system.save_game(
        "Player",
        rupiah,
        inventory.inventory,
        gacha.get_pity_state(),
        []
    )

    title.configure(
        text="✅ Data Successfully Saved!",
        text_color="lightgreen"
    )

def load_data():

    global rupiah

    data = save_system.load_game()

    # jika data kosong
    if data is None:

        title.configure(
            text="❌ Save Data Not Found!",
            text_color="red"
        )

        return

    # load inventory
    inventory.inventory = data["inventory"]

    # load rupiah
    rupiah = data["rupiah"]

    # load pity
    gacha.set_pity_state(
        data["pity_state"]
    )

    # update UI info
    player_info.configure(
        text=f"💵 Rupiah : {rupiah}    🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90"
    )

    title.configure(
        text="✅ Data Successfully Loaded!",
        text_color="lightgreen"
    )

def show_inventory(filtered_list=None):

    inventory_window = ctk.CTkToplevel(app)

    inventory_window.title("Inventory")
    inventory_window.geometry("1100x700")

    # gunakan inventory asli jika tidak ada filter
    if filtered_list is None:

        filtered_list = inventory.inventory

    # =========================
    # TITLE
    # =========================

    inventory_title = ctk.CTkLabel(
        inventory_window,
        text="🎒 CHARACTER INVENTORY 🎒",
        font=("Arial", 28, "bold")
    )

    inventory_title.pack(pady=20)

    # =========================
    # SEARCH FRAME
    # =========================

    search_frame = ctk.CTkFrame(inventory_window)

    search_frame.pack(pady=10)

    search_entry = ctk.CTkEntry(
        search_frame,
        placeholder_text="Search Character...",
        width=300
    )

    search_entry.grid(
        row=0,
        column=0,
        padx=10
    )

    def perform_search():

        keyword = search_entry.get().lower()

        filtered = []

        for char in inventory.inventory:

            if keyword in char["name"].lower():

                filtered.append(char)

        inventory_window.destroy()

        show_inventory(filtered)

    search_button = ctk.CTkButton(
        search_frame,
        text="Search",
        command=perform_search
    )

    search_button.grid(
        row=0,
        column=1,
        padx=10
    )

    def sort_inventory():

        rarity_order = {
            "SSR": 0,
            "SR": 1,
            "R": 2
        }

        sorted_list = sorted(
            inventory.inventory,
            key=lambda char: rarity_order[char["rarity"]]
        )

        inventory_window.destroy()

        show_inventory(sorted_list)

    sort_button = ctk.CTkButton(
        search_frame,
        text="Sort by Rarity",
        command=sort_inventory
    )

    sort_button.grid(
        row=0,
        column=2,
        padx=10
    )

    # =========================
    # SCROLLABLE FRAME
    # =========================

    scroll_frame = ctk.CTkScrollableFrame(
        inventory_window,
        width=1000,
        height=550
    )

    scroll_frame.pack(
        padx=20,
        pady=20,
        fill="both",
        expand=True
    )

    # =========================
    # INVENTORY GRID
    # =========================

    for index, char in enumerate(filtered_list):

        row = index // 5
        column = index % 5

        char_name = char["name"]
        char_rarity = char["rarity"]

        char_image_path = BASE_DIR / char["image"]

        # rarity color
        if char_rarity == "SSR":
            rarity_color = "#FFD700"

        elif char_rarity == "SR":
            rarity_color = "#C77DFF"

        else:
            rarity_color = "#7FDBFF"

        # load image
        char_image = ctk.CTkImage(
            light_image=Image.open(char_image_path),
            dark_image=Image.open(char_image_path),
            size=(120, 120)
        )

        # card
        card = ctk.CTkFrame(
            scroll_frame,
            border_width=2,
            border_color=rarity_color,
            fg_color="#2b2b2b"
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=10
        )

        # image
        image_label = ctk.CTkLabel(
            card,
            image=char_image,
            text=""
        )

        image_label.image = char_image

        image_label.pack(pady=5)

        # rarity
        rarity_label = ctk.CTkLabel(
            card,
            text=char_rarity,
            text_color=rarity_color,
            font=("Arial", 16, "bold")
        )

        rarity_label.pack()

        # name
        name_label = ctk.CTkLabel(
            card,
            text=char_name,
            wraplength=120
        )

        name_label.pack(pady=5)
# Gacha 1x
def pull_one():

    global rupiah

    # cek uang cukup atau tidak
    if rupiah < 160:

        title.configure(
            text="❌ Uang Tidak Cukup!"
        )

        return

    # kurangi uang
    rupiah -= 160

    # ambil character dari sistem gacha
    character = gacha.pull_once()
    
    inventory.inventory.append(character)
    
    if character["rarity"] == "SSR":

        play_gif(SSR_GIF)

    else:

        play_gif(R_SR_GIF)

    # ambil data
    char_name = character["name"]
    char_rarity = character["rarity"]
    
    if char_rarity == "SSR":
        rarity_color = "#FFD700"   # gold

    elif char_rarity == "SR":
        rarity_color = "#C77DFF"   # ungu

    else:
        rarity_color = "#7FDBFF"   # biru
        
    char_image = BASE_DIR / character["image"]

    # update title
    title.configure(
        text=f"✨ {char_rarity} : {char_name} ✨",
        text_color=rarity_color
    )

    # update info player
    player_info.configure(
        text=f"💵 Rupiah : {rupiah}    🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90"
    )

    # load image baru
    new_image = ctk.CTkImage(
        light_image=Image.open(char_image),
        dark_image=Image.open(char_image),
        size=(300, 300)
    )

    # update image
    image_label.configure(
        image=new_image
    )

    image_label.image = new_image

# Gacha 10x
def pull_ten():

    global rupiah
        
    # cek uang cukup
    if rupiah < 1600:

        title.configure(
            text="❌ Uang Tidak Cukup!",
            text_color="red"
        )

        return

    # kurangi uang
    rupiah -= 1600

    # pull 10
    results = gacha.pull_ten()
    
    inventory.inventory.extend(results)
    
    has_ssr = any(
        char["rarity"] == "SSR"
        for char in results
    )

    # pilih animation
    if has_ssr:

        play_gif(SSR_GIF)

    else:

        play_gif(R_SR_GIF)

    # update pity info
    player_info.configure(
        text=f"💵 Rupiah : {rupiah}    🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90"
    )

    # siapkan text hasil
    result_text = ""

    for index, char in enumerate(results, start=1):

        rarity = char["rarity"]
        name = char["name"]

        result_text += f"{index}. [{rarity}] {name}\n"

    #Popup
    show_pull_result(results)

    # tampilkan character terakhir di main image
    last_char = results[-1]

    char_name = last_char["name"]
    char_rarity = last_char["rarity"]
    char_image = BASE_DIR / last_char["image"]

    # rarity color
    if char_rarity == "SSR":
        rarity_color = "#FFD700"

    elif char_rarity == "SR":
        rarity_color = "#C77DFF"

    else:
        rarity_color = "#7FDBFF"

    # update title
    title.configure(
        text=f"✨ {char_rarity} : {char_name} ✨",
        text_color=rarity_color
    )

    # update image
    new_image = ctk.CTkImage(
        light_image=Image.open(char_image),
        dark_image=Image.open(char_image),
        size=(300, 300)
    )

    image_label.configure(
        image=new_image
    )

    image_label.image = new_image
    
def show_pull_result(results):

    # =========================
    # WINDOW RESULT
    # =========================

    result_window = ctk.CTkToplevel(app)

    result_window.title("Pull 10x Result")
    result_window.geometry("1000x600")

    # =========================
    # TITLE
    # =========================

    result_title = ctk.CTkLabel(
        result_window,
        text="🎉 PULL RESULT 🎉",
        font=("Arial", 28, "bold")
    )

    result_title.pack(pady=20)

    # =========================
    # FRAME GRID
    # =========================

    grid_frame = ctk.CTkFrame(result_window)

    grid_frame.pack(pady=20, padx=20, fill="both", expand=True)

    # =========================
    # CHARACTER GRID
    # =========================

    for index, char in enumerate(results):

        row = index // 5
        column = index % 5

        char_name = char["name"]
        char_rarity = char["rarity"]

        char_image_path = BASE_DIR / char["image"]

        # rarity color
        if char_rarity == "SSR":
            rarity_color = "#FFD700"

        elif char_rarity == "SR":
            rarity_color = "#C77DFF"

        else:
            rarity_color = "#7FDBFF"

        # load image
        char_image = ctk.CTkImage(
            light_image=Image.open(char_image_path),
            dark_image=Image.open(char_image_path),
            size=(120, 120)
        )

        # card frame
        card = ctk.CTkFrame(
            grid_frame,
            border_width=2,
            border_color=rarity_color
        )

        card.grid(
            row=row,
            column=column,
            padx=10,
            pady=10
        )

        # image label
        image_label = ctk.CTkLabel(
            card,
            image=char_image,
            text=""
        )

        image_label.image = char_image

        image_label.pack(pady=5)

        # rarity label
        rarity_label = ctk.CTkLabel(
            card,
            text=char_rarity,
            text_color=rarity_color,
            font=("Arial", 16, "bold")
        )

        rarity_label.pack()

        # name label
        name_label = ctk.CTkLabel(
            card,
            text=char_name,
            wraplength=120
        )

        name_label.pack(pady=5)
    

# =========================
# RUN
# =========================

show_start_screen()
app.mainloop()