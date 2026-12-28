import matplotlib.pyplot as plt
import streamlit as st


def load_css():
    st.markdown("""
    <style>
    /* Animated Vice City / GTA 6 Background */
    .stApp {
        background: linear-gradient(-45deg, #090514, #1a0b2e, #0d1b3e, #240b36);
        background-size: 400% 400%;
        animation: viceGradient 14s ease infinite;
        color: #F8FAFC;
        font-family: 'Segoe UI', system-ui, sans-serif;
    }
    @keyframes viceGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    #MainMenu, footer, header { visibility: hidden; }

    /* Hero Title */
    .gta-title {
        text-align: center;
        font-size: 2.3rem;
        font-weight: 900;
        letter-spacing: 2px;
        text-transform: uppercase;
        background: linear-gradient(90deg, #ff2a85, #ff9900, #00f0ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
        text-shadow: 0 0 24px rgba(255, 42, 133, 0.35);
    }
    .gta-sub {
        text-align: center;
        color: #CBD5E1;
        font-size: 0.88rem;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 18px;
    }

    /* Single Big Glowing Board Container (for Streamlit clickable tiles) */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(15, 10, 30, 0.78) !important;
        backdrop-filter: blur(14px);
        border: 2px solid rgba(255, 42, 133, 0.65) !important;
        border-radius: 22px !important;
        padding: 18px !important;
        box-shadow: 0 0 35px rgba(255, 42, 133, 0.25), 0 0 60px rgba(0, 240, 255, 0.15) !important;
    }

    /* Big 92px Tile Buttons inside the board */
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button {
        height: 92px !important;
        width: 100% !important;
        font-size: 2rem !important;
        font-weight: 800 !important;
        border-radius: 16px !important;
        background: linear-gradient(145deg, #251347, #140a29) !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(0, 240, 255, 0.45) !important;
        box-shadow: 0 6px 18px rgba(0,0,0,0.45) !important;
        transition: transform 0.18s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s, border-color 0.2s !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button:hover:not(:disabled) {
        transform: translateY(-3px) scale(1.04) !important;
        border-color: #ff2a85 !important;
        box-shadow: 0 0 22px rgba(0, 240, 255, 0.55) !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button:active:not(:disabled) {
        transform: scale(0.90, 1.08) !important;
    }
    /* Highlight tiles that are in their correct spot using primary kind */
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button[kind="primary"] {
        background: linear-gradient(145deg, #ff2a85, #ff7b00) !important;
        border: 1px solid #fff !important;
        color: #fff !important;
        box-shadow: 0 0 20px rgba(255, 42, 133, 0.65) !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] div.stButton > button:disabled {
        opacity: 0.72 !important;
        cursor: not-allowed !important;
    }

    /* Animation HTML Board (used only while A* is solving) */
    .board-frame {
        background: rgba(15, 10, 30, 0.78);
        border: 2px solid rgba(255, 42, 133, 0.65);
        border-radius: 22px;
        padding: 18px;
        box-shadow: 0 0 35px rgba(255, 42, 133, 0.25), 0 0 60px rgba(0, 240, 255, 0.15);
    }
    .tile-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
    }
    .tile {
        height: 92px;
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(145deg, #251347, #140a29);
        color: #F8FAFC;
        border: 1px solid rgba(0, 240, 255, 0.45);
    }
    .tile.correct {
        background: linear-gradient(145deg, #ff2a85, #ff7b00);
        border-color: #fff;
        color: #fff;
        box-shadow: 0 0 20px rgba(255, 42, 133, 0.65);
    }
    .tile.blank {
        background: rgba(255,255,255,0.03);
        border: 2px dashed rgba(0, 240, 255, 0.35);
    }

    /* Mini Goal State Block */
    .goal-card {
        background: rgba(15, 10, 30, 0.72);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(0, 240, 255, 0.45);
        border-radius: 16px;
        padding: 14px;
        max-width: 170px;
        margin: 0 auto;
        text-align: center;
        box-shadow: 0 0 20px rgba(0, 240, 255, 0.15);
    }
    .goal-title {
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 2px;
        color: #00f0ff;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
    .goal-grid {
        display: grid;
        grid-template-columns: repeat(3, 38px);
        gap: 6px;
        justify-content: center;
    }
    .goal-tile {
        width: 38px;
        height: 38px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.95rem;
        background: linear-gradient(135deg, rgba(255,42,133,0.35), rgba(0,240,255,0.25));
        border: 1px solid rgba(255,255,255,0.25);
        color: #fff;
    }
    .goal-tile.zero {
        background: transparent;
        border: 1px dashed rgba(255,255,255,0.25);
    }

    /* Top Control Buttons (Magnetic + Toggle Squash) */
    div.stButton > button {
        border-radius: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
        border: 1px solid rgba(0, 240, 255, 0.5);
        background: linear-gradient(135deg, #1b1038, #0f2547);
        color: #00f0ff;
        padding: 0.55rem 0.8rem;
        transition: transform 0.18s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s, filter 0.2s;
    }
    div.stButton > button:hover {
        transform: translateY(-3px) scale(1.05);
        box-shadow: 0 8px 22px rgba(0, 240, 255, 0.4);
        border-color: #ff2a85;
        color: #fff;
    }
    div.stButton > button:active {
        transform: scale(0.88, 1.12);
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #ff2a85, #ff7b00);
        color: #fff;
        border: none;
        box-shadow: 0 0 22px rgba(255, 42, 133, 0.55);
    }

    /* Progress bar */
    .progress-wrap {
        height: 8px;
        background: rgba(255,255,255,0.08);
        border-radius: 99px;
        overflow: hidden;
        margin: 10px auto 14px auto;
    }
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #00f0ff, #ff2a85, #ff9900);
        transition: width 0.25s ease;
    }

    /* Skeleton shimmer */
    .skeleton {
        height: 18px;
        margin: 8px auto;
        border-radius: 8px;
        background: linear-gradient(90deg, #1b1038 25%, #ff2a8555 50%, #1b1038 75%);
        background-size: 200% 100%;
        animation: shimmer 1.1s infinite;
    }
    @keyframes shimmer {
        0% { background-position: 200% 0; }
        100% { background-position: -200% 0; }
    }

    /* Live Evaluation Metric Cards */
    .metric-card {
        background: rgba(15, 10, 30, 0.72);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 42, 133, 0.45);
        border-radius: 16px;
        padding: 14px;
        text-align: center;
        box-shadow: 0 0 18px rgba(255, 42, 133, 0.15);
    }
    .metric-label { font-size: 0.78rem; color: #CBD5E1; letter-spacing: 1px; text-transform: uppercase; }
    .metric-value {
        font-size: 1.9rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00f0ff, #ff2a85);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    </style>
    """, unsafe_allow_html=True)


def render_html_board(state: tuple):
    tiles_html = []
    for i, val in enumerate(state):
        if val == 0:
            tiles_html.append('<div class="tile blank"></div>')
        else:
            cls = "tile correct" if val == i + 1 else "tile"
            tiles_html.append(f'<div class="{cls}">{val}</div>')
    st.markdown(
        f'<div class="board-frame"><div class="tile-grid">{"".join(tiles_html)}</div></div>',
        unsafe_allow_html=True,
    )


def render_goal_state():
    cells = []
    for v in (1, 2, 3, 4, 5, 6, 7, 8, 0):
        if v == 0:
            cells.append('<div class="goal-tile zero"></div>')
        else:
            cells.append(f'<div class="goal-tile">{v}</div>')
    st.markdown(
        f'<div class="goal-card"><div class="goal-title">Goal State</div><div class="goal-grid">{"".join(cells)}</div></div>',
        unsafe_allow_html=True,
    )


def render_skeleton():
    st.markdown('<div class="skeleton"></div><div class="skeleton" style="width:70%;"></div>', unsafe_allow_html=True)


def draw_bar_chart(g: int, h: int, f: int):
    fig, ax = plt.subplots(figsize=(6.5, 2.2))
    fig.patch.set_facecolor("#0f0a1e")
    ax.set_facecolor("#0f0a1e")

    labels = ["f(n) = g + h", "h(n) Heuristic", "g(n) Moves"]
    values = [f, h, g]
    colors = ["#ff2a85", "#ff9900", "#00f0ff"]

    bars = ax.barh(labels, values, color=colors, height=0.55)
    ax.set_xlim(0, max(f, 10) + 6)
    ax.tick_params(colors="#F8FAFC", labelsize=9.5)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["bottom", "left"]:
        ax.spines[spine].set_color("#334155")

    for bar, val in zip(bars, values):
        ax.text(
            val + 0.4,
            bar.get_y() + bar.get_height() / 2,
            str(val),
            va="center",
            color="#FFFFFF",
            fontweight="bold",
            fontsize=10,
        )

    plt.tight_layout()
    return fig
