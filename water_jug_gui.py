import tkinter as tk
from water_jug_bfs import bfs_solution

# Jug capacities
CAP_A = 4
CAP_B = 3

# Get BFS solution
solution = bfs_solution()
step = 0

def draw_jugs(a, b):
    canvas.delete("all")

    SKY_BLUE = "#87CEEB"
    OUTLINE = "black"

    # Common jug dimensions
    jug_top = 70
    jug_bottom = 300
    jug_width = 80
    jug_height = jug_bottom - jug_top

    # ================= Jug A =================
    x1 = 60
    x2 = x1 + jug_width

    # Jug A outline (open top)
    canvas.create_line(x1, jug_top, x1, jug_bottom, width=3, fill=OUTLINE)
    canvas.create_line(x2, jug_top, x2, jug_bottom, width=3, fill=OUTLINE)
    canvas.create_line(x1, jug_bottom, x2, jug_bottom, width=3, fill=OUTLINE)

    # Water in Jug A
    water_height_A = (a / CAP_A) * jug_height
    canvas.create_rectangle(
        x1 + 3,
        jug_bottom - water_height_A,
        x2 - 3,
        jug_bottom,
        fill=SKY_BLUE,
        outline=""
    )

    canvas.create_text(
        (x1 + x2) // 2,
        330,
        text=f"Jug A: {a}L",
        font=("Arial", 11, "bold")
    )

    # ================= Jug B =================
    x1 = 260
    x2 = x1 + jug_width

    # Jug B outline (open top)
    canvas.create_line(x1, jug_top, x1, jug_bottom, width=3, fill=OUTLINE)
    canvas.create_line(x2, jug_top, x2, jug_bottom, width=3, fill=OUTLINE)
    canvas.create_line(x1, jug_bottom, x2, jug_bottom, width=3, fill=OUTLINE)

    # Water in Jug B
    water_height_B = (b / CAP_B) * jug_height
    canvas.create_rectangle(
        x1 + 3,
        jug_bottom - water_height_B,
        x2 - 3,
        jug_bottom,
        fill=SKY_BLUE,
        outline=""
    )

    canvas.create_text(
        (x1 + x2) // 2,
        330,
        text=f"Jug B: {b}L",
        font=("Arial", 11, "bold")
    )

    # ================= Goal Message =================
    if a == 2:
        canvas.create_text(
            200,
            30,
            text="GOAL REACHED 🎯",
            fill="green",
            font=("Arial", 16, "bold")
        )

def next_step():
    global step
    if step < len(solution):
        a, b = solution[step]
        draw_jugs(a, b)
        step += 1

# ================= Main Window =================
root = tk.Tk()
root.title("Water Jug Problem – BFS Animation")

canvas = tk.Canvas(root, width=400, height=360)
canvas.pack()

btn = tk.Button(root, text="Next Step", command=next_step)
btn.pack(pady=10)

# Initial state
draw_jugs(0, 0)

root.mainloop()
