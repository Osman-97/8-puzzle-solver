# 🧩 8-Puzzle AI Solver (Vice Neon Edition)

An interactive **8-Puzzle Game & AI Solver** powered by the **A\* Search Algorithm**, featuring a **Vice Neon (GTA 6 inspired)** animated UI built with **Streamlit** and **Matplotlib**.

![8-Puzzle AI Solver Screenshot](screenshot.png)

## ✨ Features
- **Single Interactive Glowing Board:** Click adjacent tiles directly on the main board to play manually.
- **A\* Search Algorithm:** Optimal pathfinding using a `heapq` priority queue with `f(n) = g(n) + h(n)`.
- **Dual Heuristics:** Switch live between **H2 (Manhattan Distance)** and **H1 (Misplaced Tiles)**.
- **Smart Controls:** New Game (full state & metrics reset), two-step Confirm Reset, valid-move Shuffle, **AI Hint**, and **Live A\* Animation**.
- **Goal State Reference:** Compact neon Goal State card right beside the board.
- **Live Evaluation Dashboard:** Real-time `g(n)`, `h(n)`, `f(n)`, Expanded Nodes, Solve Time, and a live horizontal bar chart.

## 📁 Project Structure
- `ai_logic.py` — A* search, H1/H2 heuristics, solvability & state helpers
- `ui_components.py` — Vice Neon CSS, animations, Goal State card & Matplotlib chart
- `app.py` — Main Streamlit app & session state management
- `requirements.txt` — Python dependencies (`streamlit`, `matplotlib`)
- `start_app.sh` — Ubuntu one-click launch script
- `.gitignore` — Ignored files (`venv`, `__pycache__`, etc.)
- `LICENSE` — MIT License
- `puzzle_icon.png` — Desktop shortcut icon
- `screenshot.png` — App preview image
- `README.md` — Project documentation

## 🚀 How to Run Locally (Ubuntu)
1. Clone the repo: `git clone https://github.com/Osman-97/8-puzzle-solver.git`
2. Open folder: `cd 8-puzzle-solver`
3. Create & activate venv: `python3 -m venv venv && source venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Run the app: `streamlit run app.py` (or `./start_app.sh`)

## 👤 Author
**Rana Muhammad Usman** ([@Osman-97](https://github.com/Osman-97))  
BS Data Science Student | AI & Machine Learning Enthusiast

## 📄 License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.