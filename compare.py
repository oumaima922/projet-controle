import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("AMUDDU - Morocco City Comparator")
root.geometry("900x600")
root.configure(bg="#f5f5f5")

# ---------------- DATA ----------------

cities = {

    "Marrakech": {
        "tourism": 10,
        "culture": 10,
        "nature": 6,
        "beach": 2,
        "budget": 7
    },

    "Chefchaouen": {
        "tourism": 8,
        "culture": 7,
        "nature": 10,
        "beach": 1,
        "budget": 9
    },

    "Agadir": {
        "tourism": 9,
        "culture": 6,
        "nature": 7,
        "beach": 10,
        "budget": 8
    },

    "Fes": {
        "tourism": 9,
        "culture": 10,
        "nature": 5,
        "beach": 1,
        "budget": 8
    }
}

# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="AMUDDU MOROCCO CITY COMPARATOR",
    font=("Arial", 20, "bold"),
    bg="#f5f5f5",
    fg="#0b6159"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Compare Moroccan cities before planning your trip",
    font=("Arial", 11),
    bg="#f5f5f5"
)

subtitle.pack()

# ---------------- COMBOBOXES ----------------

frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=20)

tk.Label(
    frame,
    text="City 1",
    font=("Arial", 11, "bold"),
    bg="#f5f5f5"
).grid(row=0, column=0, padx=10)

city1 = ttk.Combobox(
    frame,
    values=list(cities.keys()),
    state="readonly",
    width=20
)

city1.grid(row=0, column=1, padx=10)
city1.current(0)

tk.Label(
    frame,
    text="City 2",
    font=("Arial", 11, "bold"),
    bg="#f5f5f5"
).grid(row=0, column=2, padx=10)

city2 = ttk.Combobox(
    frame,
    values=list(cities.keys()),
    state="readonly",
    width=20
)

city2.grid(row=0, column=3, padx=10)
city2.current(1)

# ---------------- RESULT BOX ----------------

result = tk.Text(
    root,
    width=95,
    height=20,
    bg="#1e1e1e",
    fg="white",
    font=("Consolas", 10)
)

result.pack(pady=20)

# ---------------- FUNCTION ----------------

def compare():

    c1 = city1.get()
    c2 = city2.get()

    if c1 == c2:
        messagebox.showwarning(
            "Warning",
            "Please choose two different cities!"
        )
        return

    score1 = sum(cities[c1].values())
    score2 = sum(cities[c2].values())

    result.delete("1.0", tk.END)

    result.insert(
        tk.END,
        f"================ CITY COMPARISON ================\n\n"
    )

    result.insert(
        tk.END,
        f"{'Category':<15}{c1:<20}{c2}\n"
    )

    result.insert(
        tk.END,
        "-" * 55 + "\n"
    )

    result.insert(
        tk.END,
        f"{'Tourism':<15}{cities[c1]['tourism']:<20}{cities[c2]['tourism']}\n"
    )

    result.insert(
        tk.END,
        f"{'Culture':<15}{cities[c1]['culture']:<20}{cities[c2]['culture']}\n"
    )

    result.insert(
        tk.END,
        f"{'Nature':<15}{cities[c1]['nature']:<20}{cities[c2]['nature']}\n"
    )

    result.insert(
        tk.END,
        f"{'Beach':<15}{cities[c1]['beach']:<20}{cities[c2]['beach']}\n"
    )

    result.insert(
        tk.END,
        f"{'Budget':<15}{cities[c1]['budget']:<20}{cities[c2]['budget']}\n"
    )

    result.insert(
        tk.END,
        "\n" + "-" * 55 + "\n"
    )

    result.insert(
        tk.END,
        f"{'TOTAL':<15}{score1:<20}{score2}\n"
    )

    result.insert(
        tk.END,
        "\n"
    )

    if score1 > score2:
        winner = c1
    elif score2 > score1:
        winner = c2
    else:
        winner = "DRAW"

    result.insert(
        tk.END,
        f"🏆 WINNER : {winner}\n\n"
    )

    result.insert(
        tk.END,
        "Legend:\n"
    )

    result.insert(
        tk.END,
        "• Tourism = Tourist attraction level\n"
    )

    result.insert(
        tk.END,
        "• Culture = Historical and cultural richness\n"
    )

    result.insert(
        tk.END,
        "• Nature = Landscapes and nature\n"
    )

    result.insert(
        tk.END,
        "• Beach = Beach quality\n"
    )

    result.insert(
        tk.END,
        "• Budget = Affordability\n"
    )

# ---------------- BUTTON ----------------

btn = tk.Button(
    root,
    text="COMPARE CITIES",
    command=compare,
    bg="#f08b3e",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20,
    height=2
)

btn.pack()

compare()

root.mainloop()