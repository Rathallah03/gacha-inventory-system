from pathlib import Path

from tkinter import messagebox
import customtkinter as ctk
from PIL import Image, ImageTk, ImageSequence, ImageOps
from PIL import Image, ImageSequence

import save_system
import inventory
import gacha
import pygame

# =========================
# GLOBAL PLAYER DATA
# =========================

player_name = "Player"

history_text = None

rupiah = 6400
daily_claimed = False

pull_history = []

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
pygame.mixer.init()


# ==================================
# START SCREEN
# ==================================

def show_start_screen():

    start_window = ctk.CTkFrame(app)
    start_window.pack(expand=True, fill="both")

    # TITLE
    
    # =========================
    # PLAYER NAME INPUT
    # =========================

    global name_entry
    
    name_entry = ctk.CTkEntry(
        start_window,
        placeholder_text="Enter Player Name",
        width=250,
        height=40,
        font=("Arial", 16)
    )

    name_entry.pack(pady=20)
    
    title = ctk.CTkLabel(
        
        start_window,
        text="✨ SEA CHAN GACHA SIMULATOR✨",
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

    global player_name
    global rupiah

    entered_name = name_entry.get().strip()

    if entered_name == "":
        messagebox.showwarning(
            "Warning",
            "Please enter player name!"
        )
        return

    player_name = entered_name

    rupiah = 10000000000

    start_window.destroy()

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

rupiah = 10000000000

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
    

    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )
    
    title = ctk.CTkLabel(
        main_frame,
        text="💙 FEATURED SSR : SEA CHAN 💙",
        font=("Arial", 26, "bold"),
        text_color="#7FDBFF"
    )

    title.pack(pady=15)
    
    player_info = ctk.CTkLabel(
        main_frame,
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.pity_counter}/90"
        ),
        font=("Arial", 16)
    )

    player_info.pack(pady=5)

    # =========================
    # BUTTON FRAME
    # =========================


    button_frame = ctk.CTkFrame(main_frame)

    button_frame.pack(pady=20)
    
    # =========================
    # PULL HISTORY PANEL
    # =========================

    global history_text

    history_frame = ctk.CTkFrame(
        main_frame,
        width=500,
        height=300
    )

    history_frame.pack(pady=30)

    history_title = ctk.CTkLabel(
        history_frame,
        text="📜 RECENT PULL HISTORY",
        font=("Arial", 20, "bold")
    )

    history_title.pack(pady=10)

    history_text = ctk.CTkTextbox(
        history_frame,
        width=500,
        height=220
    )

    history_text.pack(padx=10, pady=10)

    history_text.insert(
        "0.0",
        "No pull history yet..."
    )

    history_text.configure(state="disabled")
    
    # =========================
    # SEA CHAN ICON
    # =========================

    sea_icon = ctk.CTkImage(
        light_image=Image.open(
            r"D:\ratha\Documents\Visual Studio Code\Python\tubes_sg_sea\gacha-inventory-system\assets\seachan.png"
        ),
        dark_image=Image.open(
            r"D:\ratha\Documents\Visual Studio Code\Python\tubes_sg_sea\gacha-inventory-system\assets\seachan.png"
        ),
        size=(220, 220)
    )

    sea_icon_label = ctk.CTkLabel(
        main_frame,
        image=sea_icon,
        text=""
    )

    sea_icon_label.pack(
        pady=20
    )
    
    sea_text = ctk.CTkLabel(
        main_frame,
        text="SEA Laboratory",
        font=("Arial", 18, "bold"),
        text_color="gray"
    )

    sea_text.pack()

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
    

    # =========================
    # LOAD IMAGE
    # =========================
    
    daily_button = ctk.CTkButton(
        button_frame,
        text="Claim Daily Reward",
        command=claim_daily_reward
    )

    daily_button.grid(
        row=0,
        column=4,
        padx=10
    )


# =========================
# BUTTONS
# =========================

def play_gif(gif_path):
    
    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()
    gif_window = ctk.CTkToplevel(app)
    gif_window.attributes("-fullscreen", True)
    

    
    gif_window.geometry(
        f"{screen_width}x{screen_height}+0+0"
    )
    
    gif_window.overrideredirect(True)
    gif_window.title("Gacha Animation")

    # Pastikan window gacha berada di paling depan layar
    gif_window.lift()
    gif_window.focus_force()

    gif_label = ctk.CTkLabel(
        gif_window,
        fg_color="black",
        text=""
    )
    # Menggunakan pack fill both untuk memastikan label memenuhi seluruh window
    gif_label.pack(fill="both", expand=True)

    gif = Image.open(gif_path)
    frames = []



    for frame in ImageSequence.Iterator(gif):
        # Mengubah ImageOps.fit menjadi frame.resize agar dipaksa fullscreen
        frame_resized = frame.resize(
            (screen_width, screen_height),
            Image.Resampling.LANCZOS
        )
        frames.append(
            ImageTk.PhotoImage(frame_resized)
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
        player_name,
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
    
    global player_name

    global rupiah

    data = save_system.load_game()

    # jika data kosong
    if data is None:

        title.configure(
            text="❌ Save Data Not Found!",
            text_color="red"
        )

        return
    
    player_name = data["player_name"]
    
    # load inventory
    inventory.inventory = data["inventory"]

    # load rupiah
    rupiah = data["rupiah"]

    # load pity
    gacha.set_pity_state(
        data["pity_state"]
    )

    # update UI info
    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )

    player_info.configure(
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90      "
            f"{rate_status}"
        )
    )

    title.configure(
        text="✅ Data Successfully Loaded!",
        text_color="lightgreen"
    )

def show_inventory(filtered_list=None):

    inventory_window = ctk.CTkToplevel(app)
    
    inventory_window.lift()

    inventory_window.focus_force()

    inventory_window.grab_set()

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

        row = index // 8
        column = index % 8

        char_name = char["name"]
        
        constellation = f"C{char['count'] - 1}"
            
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
            size=(140, 190)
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
            padx=20,
            pady=20
        )

        # image
        image_label = ctk.CTkLabel(
            card,
            image=char_image,
            text=""
        )

        image_label.image = char_image

        image_label.pack(pady=(15,10))
        
        name_label = ctk.CTkLabel(
            card,
            text=char["name"],
            font=("Arial", 16, "bold"),
            wraplength=150
        )

        name_label.pack(
            pady=(5,0)
        )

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
            text=f"✦ C{char['count'] - 1}",
            font=("Arial", 14, "bold"),
            wraplength=120
        )

        name_label.pack(pady=5)
        
def claim_daily_reward():

    global rupiah
    global daily_claimed

    if daily_claimed:

        messagebox.showinfo(
            "Daily Reward",
            "Daily reward already claimed!"
        )
        return

    rupiah += 1600

    daily_claimed = True

    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )

    player_info.configure(
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90      "
            f"{rate_status}"
        )
    )

    messagebox.showinfo(
        "Daily Reward",
        "+1600 Rupiah received!"
    )
    
def update_pull_history(text):

    global history_text
    global pull_history

    pull_history.insert(0, text)

    # maksimal 10 history
    pull_history = pull_history[:10]

    if history_text is not None:

        history_text.configure(state="normal")

        history_text.delete("0.0", "end")

        for item in pull_history:
            history_text.insert("end", item + "\n")

        history_text.configure(state="disabled")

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
    
    status = inventory.add_character(character)
    
    if status == "duplicate":

        if character["rarity"] == "R":
            rupiah += 500

        elif character["rarity"] == "SR":
            rupiah += 750

        elif character["rarity"] == "SSR":
            rupiah += 1600
            
    char_name = character["name"]

    if status == "duplicate":
        char_name += " (Duplicate)"

    history_entry = f"[{character['rarity']}] {char_name}"

    
    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )

    player_info.configure(
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90      "
            f"{rate_status}"
        )
    )
    
    if character["rarity"] == "SSR":

        pygame.mixer.music.load(
            r"D:\ratha\Documents\Visual Studio Code\Python\tubes_sg_sea\gacha-inventory-system\sound\ssr.mp3"
        )

        pygame.mixer.music.set_volume(0.4)

        pygame.mixer.music.play()

        play_gif(SSR_GIF)

    else:

        play_gif(R_SR_GIF)
        
    update_pull_history(history_entry)  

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
    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )

    player_info.configure(
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90      "
            f"{rate_status}"
        )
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
    
    show_pull_result([
        (character, status)
    ])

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
    
    pull_results = inventory.add_characters_bulk(results)
    
    has_ssr = any(
        char["rarity"] == "SSR"
        for char in results
    )

    # pilih animation
    if has_ssr:

        pygame.mixer.music.load(
            r"D:\ratha\Documents\Visual Studio Code\Python\tubes_sg_sea\gacha-inventory-system\sound\ssr.mp3"
        )

        pygame.mixer.music.set_volume(0.4)

        play_gif(SSR_GIF)

    else:

        play_gif(R_SR_GIF)

    # update pity info
    rate_status = (
        "◆ RATE ON"
        if gacha.get_pity_state()["is_guaranteed"]
        else "◆ RATE OFF"
    )

    player_info.configure(
        text=(
            f"👤 {player_name}      "
            f"💵 Rupiah : {rupiah}      "
            f"🎯 Pity : {gacha.get_pity_state()['pity_counter']}/90      "
            f"{rate_status}"
        )
    )

    # siapkan text hasil
    result_text = ""

    for index, (char, status) in enumerate(pull_results, start=1):

        rarity = char["rarity"]
        name = char["name"]
        
        if status == "duplicate":
            name += " (Duplicate)"
            
        result_text += f"{index}. [{rarity}] {name}\n"
        
        history_entry = f"[{rarity}] {name}"

        update_pull_history(history_entry)

    #Popup
    
    if has_ssr:
        app.after(
            700,
            pygame.mixer.music.play
        )
    
    show_pull_result(pull_results)

    
def show_pull_result(pull_results):

    # =========================
    # WINDOW RESULT
    # =========================

    result_window = ctk.CTkToplevel(app)
    
    result_window.lift()

    result_window.focus_force()

    result_window.grab_set()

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
    
    for i in range(8):
        grid_frame.grid_columnconfigure(
            i,
            weight=1
        )

    # =========================
    # CHARACTER GRID
    # =========================

    for index, (char, status) in enumerate(pull_results):

        row = index // 5
        column = index % 5

        char_name = char["name"]
        
        if status == "duplicate":
            char_name += " (Duplicate)"
            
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
            size=(140, 190)
        )

        # card frame
        card = ctk.CTkFrame(
            grid_frame,
            width=180,
            height=300,
            corner_radius=15,
            border_width=3,
            border_color=rarity_color
        )

        card.pack_propagate(False)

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

        image_label.pack(pady=(15,10)) 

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