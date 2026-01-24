# WaterJugBFS

## Water Jug Problem – BFS Simulation using Python

This project solves the classic **Water Jug Problem** using **State Space Search** and **Breadth First Search (BFS)**.  
A **Python Tkinter GUI** is used to visually simulate the step-by-step solution.

---

## Problem Description

- **Jug A Capacity:** 4 Liters  
- **Jug B Capacity:** 3 Liters  
- **Goal:** Obtain exactly **2 liters of water in Jug A**

---

## State Space Formulation

### State Representation
A state is represented as:


Where:
- `x` = amount of water in Jug A  
- `y` = amount of water in Jug B  

### Initial State
(0, 0)

### Goal State
(2, y)


---

## Operators

The following operations are allowed:

1. Fill Jug A  
2. Fill Jug B  
3. Empty Jug A  
4. Empty Jug B  
5. Pour Jug A → Jug B  
6. Pour Jug B → Jug A  

---

## Algorithm Used

**Breadth First Search (BFS)** is used to explore the state space.  
BFS guarantees the shortest sequence of steps from the initial state to the goal state.

---

## Project Structure

WaterJugBFS/
│
├── water_jug_bfs.py # BFS logic
├── water_jug_gui.py # Tkinter animation
├── README.md


---

## How to Run the Project

> ⚠️ This project uses Python Tkinter and **cannot be executed directly on GitHub**.

### Steps:

1. Clone the repository:


2. Open the project folder:
cd WaterJugBFS


3. Run the GUI simulation:
python water_jug_gui.py


---

## Output

- Displays two water jugs with **sky-blue water**
- Shows step-by-step BFS transitions
- Displays **GOAL REACHED** when Jug A contains 2 liters

---

## Conclusion

The Water Jug Problem was successfully implemented using **Breadth First Search** and visualized using **Python Tkinter**.  
The simulation clearly demonstrates state-space transitions and the optimal solution path.

---

## Execution Note

This is a **desktop-based Python project**.  
The animation runs locally and does not execute inside a web browser or GitHub Pages.

---

## Author

Sindhu


