import tkinter as tk
import random

# --- Function Definitions ---

def load_jokes(filename):
    """Load jokes from a text file, splitting setup and punchline."""
    jokes = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if "?" in line:
                setup, punchline = line.split("?", 1)
                jokes.append((setup + "?", punchline.strip()))
    return jokes

def show_setup():
    """Display a random joke setup."""
    global current_joke
    current_joke = random.choice(jokes)
    text_label.config(text=current_joke[0])
    punchline_button.config(state="normal")
    joke_button.config(state="disabled")

def show_punchline():
    """Show the punchline of the current joke."""
    text_label.config(text=current_joke[1])
    punchline_button.config(state="disabled")
    joke_button.config(state="normal")

def quit_app():
    root.destroy()

def on_enter(e):
    e.widget.config(bg="#3498db", fg="white")

def on_leave(e):
    e.widget.config(bg="#e0e0e0", fg="#222")


# --- GUI Setup ---

root = tk.Tk()
root.title("Alexa Joke Teller")
root.geometry("520x360")
root.config(bg="#fafafa")
root.resizable(False, False)

# Load jokes
jokes = load_jokes("randomJokes.txt")
current_joke = None

# --- Modern Style Settings ---
font_title = ("Segoe UI", 18, "bold")
font_text = ("Segoe UI", 13)
font_button = ("Segoe UI", 12, "bold")

# --- Frame Containers ---
card = tk.Frame(root, bg="white", bd=0, relief="flat", highlightbackground="#ddd", highlightthickness=1)
card.place(relx=0.5, rely=0.5, anchor="center", width=460, height=280)

# --- Widgets ---
title_label = tk.Label(card, text="Alexa, tell me a joke!", font=font_title, bg="white", fg="#333")
title_label.pack(pady=(20, 10))

text_label = tk.Label(card, text="Click below to hear a joke!", wraplength=420,
                      font=font_text, bg="white", fg="#555", justify="center")
text_label.pack(pady=(10, 30))

button_frame = tk.Frame(card, bg="white")
button_frame.pack(pady=10)

# --- Buttons with Hover Effects ---
def make_button(parent, text, command, state="normal"):
    btn = tk.Button(
        parent, text=text, command=command, state=state,
        bg="#e0e0e0", fg="#222", font=font_button,
        activebackground="#3498db", activeforeground="white",
        bd=0, relief="flat", padx=12, pady=8, cursor="hand2"
    )
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

joke_button = make_button(button_frame, "Tell me a Joke", show_setup)
joke_button.grid(row=0, column=0, padx=8)

punchline_button = make_button(button_frame, "Show Punchline", show_punchline, state="disabled")
punchline_button.grid(row=0, column=1, padx=8)

quit_button = make_button(card, "Quit", quit_app)
quit_button.pack(pady=(20, 0))

# --- Run App ---
root.mainloop()






