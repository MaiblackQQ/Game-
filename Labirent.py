import streamlit as st

st.set_page_config(page_title="Labirent Oyunu", page_icon="🧩", layout="centered")

# ---------- OYUN VERİLERİ ----------

# 0: boş yol, 1: duvar
DEFAULT_MAZE = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,1,0,1,0,1],
    [1,1,1,1,0,1,0,1,0,1],
    [1,0,0,1,0,0,0,0,0,1],
    [1,0,0,0,0,1,1,1,0,1],
    [1,1,1,1,1,1,1,1,1,1],
]

START_POS = (1, 1)   # satır, sütun
END_POS   = (8, 8)   # satır, sütun

WALL_EMOJI   = "⬛"
PATH_EMOJI   = "⬜"
PLAYER_EMOJI = "🧍"
END_EMOJI    = "🏁"


# ---------- YARDIMCI FONKSİYONLAR ----------

def init_game():
    st.session_state.maze = [row[:] for row in DEFAULT_MAZE]
    st.session_state.player_pos = list(START_POS)
    st.session_state.end_pos = list(END_POS)
    st.session_state.steps = 0
    st.session_state.game_over = False


def render_maze():
    maze = st.session_state.maze
    pr, pc = st.session_state.player_pos
    er, ec = st.session_state.end_pos

    lines = []
    for r in range(len(maze)):
        row_symbols = []
        for c in range(len(maze[0])):
            if r == pr and c == pc:
                row_symbols.append(PLAYER_EMOJI)
            elif r == er and c == ec:
                row_symbols.append(END_EMOJI)
            else:
                if maze[r][c] == 1:
                    row_symbols.append(WALL_EMOJI)
                else:
                    row_symbols.append(PATH_EMOJI)
        lines.append("".join(row_symbols))
    # Monospace font ile daha düzgün görünür
    maze_str = "\n".join(lines)
    st.markdown(f"<pre style='font-size: 24px'>{maze_str}</pre>", unsafe_allow_html=True)


def move_player(dr, dc):
    if st.session_state.game_over:
        st.warning("Oyun bitti, tekrar oynamak için 'Yeniden Başlat' butonuna bas.")
        return

    r, c = st.session_state.player_pos
    nr, nc = r + dr, c + dc

    # Sınır kontrolü
    if nr < 0 or nr >= len(st.session_state.maze) or nc < 0 or nc >= len(st.session_state.maze[0]):
        st.info("🧱 Sınırın dışına çıkamazsın!")
        return

    # Duvar mı?
    if st.session_state.maze[nr][nc] == 1:
        st.info("🧱 Orada duvar var, başka bir yöne dene.")
        return

    # Hareket et
    st.session_state.player_pos = [nr, nc]
    st.session_state.steps += 1

    # Bitişe geldiyse
    if [nr, nc] == st.session_state.end_pos:
        st.session_state.game_over = True
        st.balloons()
        st.success(f"Tebrikler! {st.session_state.steps} adımda çıktın 🎉")



# ---------- SAYFA / OYUN AKIŞI ----------

if "player_pos" not in st.session_state:
    init_game()

st.title("🧩 Labirent Oyunu")
st.write("🧍 Oyuncuyu butonlarla hareket ettir, **🏁 çıkışa** ulaş!")

# Labirenti göster
render_maze()

col_info1, col_info2 = st.columns(2)
with col_info1:
    st.metric("Adım Sayısı", st.session_state.steps)
with col_info2:
    if st.session_state.game_over:
        st.markdown("**Durum:** 🟢 Oyun bitti")
    else:
        st.markdown("**Durum:** 🔵 Devam ediyor")

st.markdown("---")

# Kontroller
st.subheader("Kontroller")

up_col = st.columns(3)
with up_col[1]:
    if st.button("⬆ Yukarı"):
        move_player(-1, 0)

mid_cols = st.columns(3)
with mid_cols[0]:
    if st.button("⬅ Sol"):
        move_player(0, -1)
with mid_cols[2]:
    if st.button("Sağ ➡"):
        move_player(0, 1)

down_col = st.columns(3)
with down_col[1]:
    if st.button("⬇ Aşağı"):
        move_player(1, 0)

st.markdown("---")

if st.button("🔄 Yeniden Başlat"):
    init_game()
    st.info("Oyun sıfırlandı, tekrar dene!")
