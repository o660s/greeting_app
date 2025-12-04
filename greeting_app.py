import tkinter as tk
from tkinter import messagebox, ttk
import random

# Create main window
app = tk.Tk()
app.title("Interactive Greeting App")
app.geometry("350x350")
app.resizable(False, False)

# Function to generate greeting
def generate_greeting():
    name = name_entry.get()
    mood = mood_var.get()
    time = time_var.get()

    if not name or mood == "" or time == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    greetings = {
        "Morning": "Good Morning",
        "Afternoon": "Good Afternoon",
        "Evening": "Good Evening",
        "Night": "Good Night"
    }

    moods = {
        "Happy": "😊 It's great to see you happy!",
        "Sad": "😔 Hope you feel better soon.",
        "Excited": "🤩 Your excitement is amazing!",
        "Tired": "😴 Don't forget to take some rest."
    }

    result = f"{greetings[time]} {name}\n{moods[mood]}"
    output_label.config(text=result)

# Random greeting function
def random_greeting():
    messages = [
        "🌟 Have a wonderful day!",
        "🎉 Keep up the great work!",
        "😊 You are doing awesome!",
        "💡 Believe in yourself!",
        "🔥 Never give up!"
    ]
    output_label.config(text=random.choice(messages))

# Reset function
def reset_app():
    name_entry.delete(0, tk.END)
    mood_menu.current(0)
    time_menu.current(0)
    output_label.config(text="")

# -------- UI -------- #

tk.Label(app, text="Interactive Greeting App", font=("Arial", 14, "bold")).pack(pady=10)

# Name field
tk.Label(app, text="Enter your name:").pack()
name_entry = tk.Entry(app)
name_entry.pack()

# Mood selection
tk.Label(app, text="Select your mood:").pack()
mood_var = tk.StringVar()
mood_menu = ttk.Combobox(app, textvariable=mood_var, state="readonly")
mood_menu['values'] = ("", "Happy", "Sad", "Excited", "Tired")
mood_menu.current(0)
mood_menu.pack()

# Time selection
tk.Label(app, text="Select time of day:").pack()
time_var = tk.StringVar()
time_menu = ttk.Combobox(app, textvariable=time_var, state="readonly")
time_menu['values'] = ("", "Morning", "Afternoon", "Evening", "Night")
time_menu.current(0)
time_menu.pack()

# Buttons
tk.Button(app, text="Generate Greeting", command=generate_greeting).pack(pady=5)
tk.Button(app, text="Surprise Me!", command=random_greeting, bg="orange").pack(pady=5)
tk.Button(app, text="Reset", command=reset_app, bg="gray").pack(pady=5)

# Output label
output_label = tk.Label(app, text="", font=("Arial", 12))
output_label.pack(pady=10)

# Run application
app.mainloop()
