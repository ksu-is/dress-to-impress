import tkinter as tk
import random

# Game colors
background = "#FFF1F5"
cream = "#FFFCF8"
rose = "#922D59"
soft_pink = "#F5DEE7"

# Create the main game window
window = tk.Tk()
window.title("Dress to Impress")
window.geometry("600x500")
window.configure(bg=background)

# Game title
title = tk.Label(
    window,
    text="Dress to Impress",
    font=("Georgia", 36, "bold italic"),
    bg=background,
    fg=rose
)
title.pack(pady=20)

# Game tagline
tagline = tk.Label(
    window,
    text="Your style. Your runway.",
    font=("Georgia", 14, "italic"),
    bg=background,
    fg=rose
)
tagline.pack(pady=5)

# Welcome message
welcome = tk.Label(
    window,
    text="Welcome to Dress to Impress!\nGet ready to show off your style!",
    font=("Arial", 16, "bold"),
    bg=background,
    fg=rose
)
welcome.pack(pady=15)

# List of fashion themes
themes = ["Casual", "Red Carpet", "Beach Day"]

# Store the player's clothing selections
top_choice = tk.StringVar(value="Not selected")
bottom_choice = tk.StringVar(value="Not selected")
shoe_choice = tk.StringVar(value="Not selected")

# Function to start the game
def start_game():
    global theme
    theme = random.choice(themes)
    welcome.config(text="YOUR THEME: " + theme.upper())
    start_button.pack_forget()
    outfit_frame.pack(pady=10)

# Start Game button
start_button = tk.Button(
    window,
    text="Start Styling",
    font=("Arial", 18, "bold"),
    fg=rose,
    command=start_game,
    padx=20,
    pady=8,
    cursor="hand2"
)
start_button.pack(pady=20)

# Create the outfit selection area
outfit_frame = tk.Frame(window, bg=background)

# Top selections
tk.Label(outfit_frame, text="Choose a Top",
         bg="#FFF0F5", fg="#A63368",
         font=("Georgia", 16, "bold")).pack()

top_frame = tk.Frame(outfit_frame, bg="#FFF0F5")
top_frame.pack(pady=5)

tk.Button(top_frame, text="T-Shirt",
          command=lambda: top_choice.set("T-Shirt")).pack(side="left")

tk.Button(top_frame, text="Sparkly Top",
          command=lambda: top_choice.set("Sparkly Top")).pack(side="left")

tk.Button(top_frame, text="Tank Top",
          command=lambda: top_choice.set("Tank Top")).pack(side="left")
tk.Button(top_frame, text="Hoodie",
          command=lambda: top_choice.set("Hoodie")).pack(side="left")

tk.Button(top_frame, text="Corset Top",
          command=lambda: top_choice.set("Corset Top")).pack(side="left")

tk.Button(top_frame, text="Crop Top",
          command=lambda: top_choice.set("Crop Top")).pack(side="left")

# Bottom selections
tk.Label(outfit_frame, text="Choose a Bottom",
         bg="#FFF0F5", fg="#A63368",
         font=("Georgia", 16, "bold")).pack()

bottom_frame = tk.Frame(outfit_frame, bg="#FFF0F5")
bottom_frame.pack(pady=5)

tk.Button(bottom_frame, text="Jeans",
          command=lambda: bottom_choice.set("Jeans")).pack(side="left")

tk.Button(bottom_frame, text="Skirt",
          command=lambda: bottom_choice.set("Skirt")).pack(side="left")

tk.Button(bottom_frame, text="Shorts",
          command=lambda: bottom_choice.set("Shorts")).pack(side="left")
tk.Button(bottom_frame, text="Leggings",
          command=lambda: bottom_choice.set("Leggings")).pack(side="left")

tk.Button(bottom_frame, text="Dress Pants",
          command=lambda: bottom_choice.set("Dress Pants")).pack(side="left")

tk.Button(bottom_frame, text="Linen Pants",
          command=lambda: bottom_choice.set("Linen Pants")).pack(side="left")

# Shoe selections
tk.Label(outfit_frame, text="Choose Your Shoes",
         bg="#FFF0F5", fg="#A63368",
         font=("Georgia", 16, "bold")).pack()

shoe_frame = tk.Frame(outfit_frame, bg="#FFF0F5")
shoe_frame.pack(pady=5)

tk.Button(shoe_frame, text="Sneakers",
          command=lambda: shoe_choice.set("Sneakers")).pack(side="left")

tk.Button(shoe_frame, text="Heels",
          command=lambda: shoe_choice.set("Heels")).pack(side="left")

tk.Button(shoe_frame, text="Sandals",
          command=lambda: shoe_choice.set("Sandals")).pack(side="left")
tk.Button(shoe_frame, text="Boots",
          command=lambda: shoe_choice.set("Boots")).pack(side="left")

tk.Button(shoe_frame, text="Ballet Flats",
          command=lambda: shoe_choice.set("Ballet Flats")).pack(side="left")

tk.Button(shoe_frame, text="Flip Flops",
          command=lambda: shoe_choice.set("Flip Flops")).pack(side="left")

# Display the player's selections
tk.Label(outfit_frame, text="Your Selected Outfit",
         bg="#FFF0F5", fg="#A63368",
         font=("Georgia", 16, "bold")).pack()
tk.Label(outfit_frame, textvariable=top_choice,
         bg="#FFF0F5").pack()

tk.Label(outfit_frame, textvariable=bottom_choice,
         bg="#FFF0F5").pack()

tk.Label(outfit_frame, textvariable=shoe_choice,
         bg="#FFF0F5").pack()

# Function to calculate the outfit score
def calculate_score():
    if top_choice.get() == "Not selected" or bottom_choice.get() == "Not selected" or shoe_choice.get() == "Not selected":
            score_label.config(text="")
            feedback_label.config(text="Please select all clothing items!")
            return
    score = 0

    if theme == "Casual":
        if top_choice.get() in ["T-Shirt", "Hoodie"]:
            score += 10
        if bottom_choice.get() in ["Jeans", "Leggings"]:
            score += 10
        if shoe_choice.get() in ["Sneakers", "Boots"]:
            score += 10

    elif theme == "Red Carpet":
        if top_choice.get() in ["Sparkly Top", "Corset Top"]:
            score += 10
        if bottom_choice.get() in ["Skirt", "Dress Pants"]:
            score += 10
        if shoe_choice.get() in ["Heels", "Ballet Flats"]:
            score += 10

    elif theme == "Beach Day":
        if top_choice.get() in ["Tank Top", "Crop Top"]:
            score += 10
        if bottom_choice.get() in ["Shorts", "Linen Pants"]:
            score += 10
        if shoe_choice.get() in ["Sandals", "Flip Flops"]:
            score += 10

    score_label.config(text="Your Score: " + str(score) + "/30")
    if score == 30:
        feedback_label.config(text="Amazing! You dressed to impress!")
    elif score == 20:
        feedback_label.config(text="Great job! Almost perfect!")
    elif score == 10:
        feedback_label.config(text="Nice try! Keep practicing!")
    else:
        feedback_label.config(text="Better luck next time!")

# Submit Outfit button
submit_button = tk.Button(
    outfit_frame,
    text="Submit Outfit",
    font=("Georgia", 16, "bold"),
    fg="#A63368",
    command=calculate_score
)
submit_button.pack(pady=10)

# Display the player's score
score_label = tk.Label(
    outfit_frame,
    text="",
    font=("Arial", 16, "bold"),
    bg="#FFF0F5",
    fg="deeppink"
)
score_label.pack()

# Display feedback
feedback_label = tk.Label(
    outfit_frame,
    text="",
    font=("Arial", 14),
    bg="#FFF0F5"
)
feedback_label.pack(pady=5)

# Function to restart the game
def play_again():
    top_choice.set("Not selected")
    bottom_choice.set("Not selected")
    shoe_choice.set("Not selected")
    score_label.config(text="")
    feedback_label.config(text="")
    start_game()

# Play Again button
play_again_button = tk.Button(
    outfit_frame,
    text="Play Again",
    font=("Georgia", 16, "bold"),
    fg="#A63368",
    command=play_again
)
play_again_button.pack(pady=10)

# Keep the game window open
window.mainloop()
