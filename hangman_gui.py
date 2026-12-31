import tkinter as tk
import random
# ========قائمة الكلمات الخاصة باللعبة ========
hangman_words = {
    "cat": "small furry pet",
    "dog": "loyal pet animal",
    "fox": "clever wild animal",
    "wolf": "hunts in packs",
    "lion": "king of the jungle",
    "tiger": "big striped cat",
    "zebra": "black and white stripes",
    "horse": "fast riding animal",
    "camel": "lives in the desert",
    "monkey": "loves climbing trees",
    "whale": "giant sea mammal",
    "shark": "sharp teeth predator",
    "dolphin": "smart sea mammal",
    "crab": "walks sideways",
    "frog": "jumps and croaks",
    "duck": "swims and quacks",
    "bird": "has wings and feathers",
    "hawk": "sharp eyed hunter",
    "egypt": "land of pyramids",
    "spain": "famous for flamenco",
    "china": "the great wall",
    "italy": "famous for pizza",
    "paris": "city of light",
    "tokyo": "capital of japan",
    "berlin": "capital of germany",
    "beach": "sand and waves",
    "forest": "full of trees",
    "island": "land surrounded by water",
    "jungle": "dense tropical woods",
    "planet": "orbits a star",
    "galaxy": "billions of stars",
    "bread": "baked daily food",
    "grape": "small purple fruit",
    "lemon": "sour yellow fruit",
    "mango": "sweet tropical fruit",
    "peach": "soft fuzzy fruit",
    "honey": "made by bees",
    "steak": "grilled red meat",
    "pilot": "flies an airplane",
    "nurse": "helps sick people",
    "judge": "works in court",
    "baker": "makes fresh bread",
    "singer": "performs music",
    "player": "joins a game",
    "chair": "used for sitting",
    "table": "flat furniture top",
    "lamp": "gives off light",
    "watch": "shows the time",
    "phone": "used for calling",
    "brush": "used for painting",
    "jacket": "worn in cold weather",
    "gloves": "worn on hands",
    "rocket": "travels to space",
    "bridge": "crosses a river",
}


WIDTH, HEIGHT = 840, 440
BG, FG = "white", "black"
LINE = 5

root = tk.Tk()
root.title("Hangman")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG, highlightthickness=0)
canvas.pack()


def rounded_rect(x1, y1, x2, y2, r):
    """مستطيل بزوايا دائرية."""
    for x, y, start in ((x1, y1, 90), (x2 - 2 * r, y1, 0),
                        (x1, y2 - 2 * r, 180), (x2 - 2 * r, y2 - 2 * r, 270)):
        canvas.create_arc(x, y, x + 2 * r, y + 2 * r, start=start, extent=90,
                          style="arc", width=LINE, outline=FG)
    for coords in ((x1 + r, y1, x2 - r, y1), (x1 + r, y2, x2 - r, y2),
                   (x1, y1 + r, x1, y2 - r), (x2, y1 + r, x2, y2 - r)):
        canvas.create_line(*coords, width=LINE, fill=FG)


# ================= منطقة الرسم: الإطار والمشنقة =================
rounded_rect(46, 25, 425, 392, 60)
canvas.create_line(128, 290, 128, 74, 231, 74, 231, 98,
                   width=LINE, fill=FG, capstyle="round", joinstyle="round")

# ================= أجزاء الرجل المشنوق (مخفية في البداية) =================
part = {"width": LINE, "state": "hidden", "tags": "man"}
man_parts = [
    canvas.create_oval(209, 98, 253, 142, outline=FG, **part),           # 1 الرأس
    canvas.create_line(231, 142, 231, 215, fill=FG, **part),             # 2 الجسم
    canvas.create_line(231, 158, 200, 188, fill=FG, **part),             # 3 اليد اليسرى
    canvas.create_line(231, 158, 262, 188, fill=FG, **part),             # 4 اليد اليمنى
    canvas.create_line(231, 215, 203, 262, fill=FG, **part),             # 5 الرجل اليسرى
    canvas.create_line(231, 215, 259, 262, fill=FG, **part),             # 6 الرجل اليمنى
]


def show_part(number):
    """إظهار جزء من الرجل، من 1 إلى 6."""
    canvas.itemconfig(man_parts[number - 1], state="normal")


def hide_man():
    """إخفاء الرجل عند بدء جولة جديدة."""
    canvas.itemconfig("man", state="hidden")


# ================= مكان العنوان / التلميح (الخط العلوي) =================
title_text = canvas.create_text(626, 50, text="", font=("Arial", 18, "bold"))
canvas.create_line(479, 74, 773, 74, width=LINE, fill=FG, capstyle="round")

# ================= مكان الكلمة المخفية (الخط المتقطع) =================
word_text = canvas.create_text(626, 108, text="", font=("Courier", 20, "bold"))
for x1, x2 in ((505, 532), (543, 566), (577, 595), (606, 633),
               (644, 666), (677, 697), (708, 724), (735, 747)):
    canvas.create_line(x1, 127, x2, 127, width=LINE, fill=FG, tags="dashes")

# !??
def show_word(word_state):
    """يعرض الكلمة. مثال: show_word("P_TH_N")."""
    canvas.delete("dashes")
    canvas.delete("letters")
    left, right = 505, 747                 # بداية ونهاية منطقة الكلمة
    slot = (right - left) / len(word_state)
    size = max(8, min(20, int(slot * 0.7)))  # الخط يصغر مع طول الكلمة

    for i, ch in enumerate(word_state):
        x1 = left + i * slot + 3
        x2 = left + (i + 1) * slot - 3
        canvas.create_line(x1, 127, x2, 127, width=LINE, fill=FG, tags="dashes")
        if ch != "_":
            canvas.create_text((x1 + x2) / 2, 108, text=ch,
                               font=("Courier", size, "bold"), tags="letters")


# ================= مكان إدخال البيانات (الحرف) =================
canvas.create_rectangle(540, 167, 730, 194, width=LINE, outline=FG)
letter_entry = tk.Entry(root, font=("Arial", 14), justify="center",
                        bd=0, highlightthickness=0, bg=BG, fg=FG,
                        insertbackground=FG)
canvas.create_window(635, 180.5, window=letter_entry, width=183, height=21)
letter_entry.focus_set()

word, hent = random.choice(list(hangman_words.items()))

verefecation_list = list(word)
player_list = []
chow_list =[]
for x in verefecation_list:
    chow_list.append("_")
print (word)
print (chow_list)
number = 0
score = 0
game_over = False
canvas.itemconfig(title_text, text="pres enter to start")
def on_enter(event=None):
    letter = letter_entry.get().lower()
    letter_entry.delete(0, tk.END)
    global hent
    global number
    global game_over
    global chow_list
    global player_list
    global verefecation_list
    global score
    print(chow_list)
    canvas.itemconfig(title_text, text= hent )
    if game_over:
        word, hent = random.choice(list(hangman_words.items()))
        verefecation_list = list(word)
        chow_list = ["_"] * len(word)
        player_list = []
        number = 0
        game_over = False
        hide_man()
        canvas.itemconfig(title_text, text=hent)
        show_word(word_state=chow_list)
        hide_man()
        return
    if letter == "" or " ":
        return
    
    if letter in player_list :
        canvas.itemconfig(title_text, text="You already tried this letter")
    elif letter in verefecation_list :
        chow_list.pop(verefecation_list.index(letter))
        chow_list.insert(verefecation_list.index(letter),letter)
        print("yes")
    else :
        number += 1
        for x in range (1, number+1):
            show_part(x)
    player_list.append(letter)
    show_word(word_state=chow_list)
    if chow_list == verefecation_list :
        score += 1
        canvas.itemconfig(title_text, text="Congratulations, you won! ^_^")
        set_score(score)
        game_over = True
    elif number == 6:
        canvas.itemconfig(title_text, text="You lost x_x")
        game_over = True
    

letter_entry.bind("<Return>", on_enter)

# ================= مكان السكور (المستطيل السفلي) =================
canvas.create_rectangle(602, 397, 814, 420, width=LINE, outline=FG)
score_text = canvas.create_text(708, 408.5, text="Score: 0",
                                font=("Arial", 11, "bold"))


def set_score(valie):
    """تحديث السكور."""
    canvas.itemconfig(score_text, text=f"Score: {valie}")

root.mainloop()
