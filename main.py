import streamlit as st
import numpy as np
import math
import matplotlib.pyplot as plt
from typing import Dict, Tuple

st.set_page_config(page_title="Spirale Ulama i Sacksa", layout="wide")
st.title("Spirale liczb pierwszych: Ulam i Sacks")

# ---------- Narzędzia ---------- #
@st.cache_data
def sieve(n: int) -> np.ndarray:
    """Zwraca maskę bool: is_prime[k] = True <=> k jest pierwszą (0..n)."""
    if n < 2:
        m = np.zeros(n + 1, dtype=bool)
        return m
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[:2] = False
    limit = int(n ** 0.5) + 1
    for p in range(2, limit):
        if is_prime[p]:
            is_prime[p * p : n + 1 : p] = False
    return is_prime

def ulam_coords(N: int) -> Dict[int, Tuple[int, int]]:
    """
    Współrzędne (x,y) dla liczb 1..N na spiralnym marszu po kratce:
    start w (0,0) od 1, potem: prawo, góra, lewo, dół... (długości kroków 1,1,2,2,3,3,...)
    """
    if N < 1:
        return {}
    x = y = 0
    coords = {1: (0, 0)}
    num = 1
    length = 1
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # prawo, góra, lewo, dół
    while num < N:
        for di, (dx, dy) in enumerate(dirs):
            steps = length
            for _ in range(steps):
                if num >= N:
                    break
                x += dx
                y += dy
                num += 1
                coords[num] = (x, y)
            # po ruchu pionowym zwiększamy długość
            if di % 2 == 1:
                length += 1
            if num >= N:
                break
    return coords

def sacks_coords(N: int, theta_mode: str = "theta=n") -> Tuple[np.ndarray, np.ndarray]:
    """
    Współrzędne w układzie biegunowym: r = sqrt(n), theta = n (klasycznie) lub theta = golden_angle * n.
    Zwraca (x, y) dla n=1..N.
    """
    GOLDEN_ANGLE = math.pi * (3 - math.sqrt(5))  # ≈ 2.399963...
    ns = np.arange(1, N + 1, dtype=np.float64)
    r = np.sqrt(ns)
    theta = ns * (GOLDEN_ANGLE if theta_mode == "theta=golden*n" else 1.0)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    return x, y

# ---------- Panel boczny ---------- #
spiral_type = st.sidebar.selectbox("Typ spirali", ["Ulam", "Sacks"])
N = st.sidebar.slider("Zakres liczb (N)", min_value=1000, max_value=200_000, value=50_000, step=1000)
theta_mode = None
if spiral_type == "Sacks":
    theta_mode = st.sidebar.selectbox("Model kąta (Sacks)", ["theta=n", "theta=golden*n"], help="Klasycznie θ=n; alternatywnie θ=φ⋅n (złoty kąt).")
pt_size = st.sidebar.slider("Wielkość punktów", 1, 6, 2, 1)
show_nonprimes = st.sidebar.checkbox("Rysuj też niepierwsze (blado)", value=False)
aspect_equal = st.sidebar.checkbox("Wymuś równe osie", value=True)

st.caption("Wskazówka: bardzo duże N mogą renderować się dłużej.")

# ---------- Obliczenia ---------- #
is_prime = sieve(N)

if spiral_type == "Ulam":
    coords = ulam_coords(N)
    xs_p, ys_p, xs_n, ys_n = [], [], [], []
    for k in range(1, N + 1):
        x, y = coords[k]
        if is_prime[k]:
            xs_p.append(x); ys_p.append(y)
        elif show_nonprimes:
            xs_n.append(x); ys_n.append(y)
    xs_p = np.array(xs_p); ys_p = np.array(ys_p)
    xs_n = np.array(xs_n); ys_n = np.array(ys_n)
else:
    x_all, y_all = sacks_coords(N, theta_mode or "theta=n")
    # is_prime jest 0..N, ale współrzędne mamy dla 1..N
    mask_prime = is_prime[1:]
    mask_non = ~mask_prime
    xs_p, ys_p = x_all[mask_prime], y_all[mask_prime]
    xs_n, ys_n = (x_all[mask_non], y_all[mask_non]) if show_nonprimes else (np.array([]), np.array([]))

# ---------- Rysowanie ---------- #
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111)

# Niepierwsze (blado)
if show_nonprimes and xs_n.size > 0:
    ax.scatter(xs_n, ys_n, s=pt_size, alpha=0.1, marker='.', linewidths=0)

# Pierwsze
ax.scatter(xs_p, ys_p, s=pt_size, alpha=0.9, marker='.', linewidths=0)

ax.set_title(f"Spirala {spiral_type} (N={N})")
ax.set_xlabel("x"); ax.set_ylabel("y")
if aspect_equal:
    ax.set_aspect('equal', 'box')
ax.grid(False)
st.pyplot(fig, clear_figure=False)

# ---------- Eksport PNG ---------- #
import io
buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
st.download_button(
    "Pobierz obraz PNG",
    data=buf.getvalue(),
    file_name=f"{spiral_type.lower()}_N{N}.png",
    mime="image/png",
)
