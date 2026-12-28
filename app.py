import time
import streamlit as st
from ai_logic import (
    GOAL_STATE,
    a_star_search,
    generate_random_solvable,
    h1_misplaced_tiles,
    h2_manhattan,
    is_adjacent,
    shuffle_valid_moves,
    swap_tiles,
)
from ui_components import (
    draw_bar_chart,
    load_css,
    render_goal_state,
    render_html_board,
    render_skeleton,
)

st.set_page_config(page_title="8-Puzzle AI • Vice Edition", page_icon="🧩", layout="wide")
load_css()


def reset_all_state(new_board: tuple):
    st.session_state.board = new_board
    st.session_state.start_board = new_board
    st.session_state.moves = 0
    st.session_state.ai_solving = False
    st.session_state.solution_moves = []
    st.session_state.expanded = 0
    st.session_state.solve_time = 0.0
    st.session_state.hint_msg = ""
    st.session_state.confirm_reset = False


if "board" not in st.session_state:
    reset_all_state(generate_random_solvable())
if "heuristic" not in st.session_state:
    st.session_state.heuristic = "H2"

# Header
st.markdown('<div class="gta-title">8-Puzzle AI Solver</div>', unsafe_allow_html=True)
st.markdown('<div class="gta-sub">Vice Neon Edition • A* Search</div>', unsafe_allow_html=True)

# Top Controls Bar
_, ctrl_col, _ = st.columns([1, 4, 1])
with ctrl_col:
    st.session_state.heuristic = st.radio(
        "Heuristic Mode",
        ["H2", "H1"],
        horizontal=True,
        label_visibility="collapsed",
        format_func=lambda x: "H2: Manhattan Distance" if x == "H2" else "H1: Misplaced Tiles",
    )
    b1, b2, b3, b4, b5 = st.columns(5)
    if b1.button("🎮 New Game", use_container_width=True):
        reset_all_state(generate_random_solvable())
        st.rerun()

    if b2.button("⚠️ Confirm?" if st.session_state.confirm_reset else "↺ Reset", use_container_width=True):
        if st.session_state.confirm_reset:
            reset_all_state(st.session_state.start_board)
            st.rerun()
        else:
            st.session_state.confirm_reset = True
            st.rerun()

    if b3.button("🔀 Shuffle", use_container_width=True):
        reset_all_state(shuffle_valid_moves(st.session_state.board, 20))
        st.rerun()

    if b4.button("💡 Hint", use_container_width=True):
        path, exp, t = a_star_search(st.session_state.board, st.session_state.heuristic)
        st.session_state.expanded = exp
        st.session_state.solve_time = t
        if path and len(path) > 1:
            next_state = path[1]
            moved_tile = st.session_state.board[next_state.index(0)]
            st.session_state.hint_msg = f"Move tile **{moved_tile}** into the blank slot!"
        else:
            st.session_state.hint_msg = "Already solved!"

    solve_clicked = b5.button("⚡ Solve A*", type="primary", use_container_width=True)

if st.session_state.hint_msg:
    st.info(st.session_state.hint_msg)
if st.session_state.board == GOAL_STATE and not solve_clicked:
    st.success(f"Mission Passed! Solved in {st.session_state.moves} moves.")

st.write("")

# Single Big Interactive Board (Center) + Goal State (Side)
_, center_box, goal_col = st.columns([1.2, 2.0, 1.2], vertical_alignment="center")

with center_box:
    board_placeholder = st.empty()
    progress_placeholder = st.empty()

    if not solve_clicked and not st.session_state.ai_solving:
        with board_placeholder.container(border=True):
            blank_idx = st.session_state.board.index(0)
            for r in range(3):
                tcols = st.columns(3, gap="small")
                for c in range(3):
                    idx = r * 3 + c
                    val = st.session_state.board[idx]
                    label = " " if val == 0 else str(val)
                    clickable = val != 0 and is_adjacent(idx, blank_idx)
                    is_correct = val != 0 and val == idx + 1
                    btn_type = "primary" if is_correct else "secondary"
                    if tcols[c].button(
                        label,
                        key=f"tile_{idx}",
                        disabled=not clickable,
                        type=btn_type,
                        use_container_width=True,
                    ):
                        st.session_state.board = swap_tiles(st.session_state.board, idx)
                        st.session_state.moves += 1
                        st.session_state.hint_msg = ""
                        st.rerun()

with goal_col:
    render_goal_state()

# Live A* Animation on the SAME single board
if solve_clicked:
    with board_placeholder.container():
        render_skeleton()
    path, exp, t = a_star_search(st.session_state.board, st.session_state.heuristic)
    st.session_state.expanded = exp
    st.session_state.solve_time = t
    if path:
        st.session_state.solution_moves = path
        st.session_state.ai_solving = True
        total = max(len(path) - 1, 1)
        for step, state in enumerate(path):
            st.session_state.board = state
            st.session_state.moves = step
            pct = int((step / total) * 100)
            with board_placeholder.container():
                render_html_board(state)
            progress_placeholder.markdown(
                f'<div class="progress-wrap"><div class="progress-fill" style="width:{pct}%;"></div></div>',
                unsafe_allow_html=True,
            )
            time.sleep(0.30)
        st.session_state.ai_solving = False
        st.rerun()

st.write("")

# Live Evaluation Section (BOTTOM)
st.markdown("### 📊 Live Evaluation")
g = st.session_state.moves
h = (
    h2_manhattan(st.session_state.board)
    if st.session_state.heuristic == "H2"
    else h1_misplaced_tiles(st.session_state.board)
)
f = g + h

m1, m2, m3, m4, m5 = st.columns(5)
m1.markdown(f'<div class="metric-card"><div class="metric-label">g(n) Moves</div><div class="metric-value">{g}</div></div>', unsafe_allow_html=True)
m2.markdown(f'<div class="metric-card"><div class="metric-label">h(n) Heuristic</div><div class="metric-value">{h}</div></div>', unsafe_allow_html=True)
m3.markdown(f'<div class="metric-card"><div class="metric-label">f(n) = g + h</div><div class="metric-value">{f}</div></div>', unsafe_allow_html=True)
m4.markdown(f'<div class="metric-card"><div class="metric-label">Expanded</div><div class="metric-value">{st.session_state.expanded}</div></div>', unsafe_allow_html=True)
m5.markdown(f'<div class="metric-card"><div class="metric-label">Time (s)</div><div class="metric-value">{st.session_state.solve_time:.3f}</div></div>', unsafe_allow_html=True)

st.write("")
st.pyplot(draw_bar_chart(g, h, f))
