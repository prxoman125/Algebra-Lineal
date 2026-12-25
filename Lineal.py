import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Vectores en 2D - Álgebra Lineal", layout="wide")

st.title("Visualizador de Vectores en el Plano Cartesiano (2D)")
st.caption("Agrega vectores desde la barra lateral para analizar su dirección, norma y ángulo respecto al eje +X.")

# Inicializar lista de vectores en session_state
if "vectores" not in st.session_state:
  st.session_state.vectores = [{"x": 3.0, "y": 2.0}]

# Paleta de colores de alto contraste para múltiples vectores
PALETA = [
    "#00B4D8",
    "#FF6B6B",
    "#51CF66",
    "#FCC419",
    "#CC5DE8",
    "#FF922B",
    "#20C997",
    "#748FFC",
]

# --- 1. BARRA LATERAL (SIDEBAR) ---
with st.sidebar:
  st.header("Configuración del vector")
  x_val = st.number_input(
      "Coordenada X",
      value=3.0,
      step=0.5,
      format="%.2f",
  )
  y_val = st.number_input(
      "Coordenada Y",
      value=2.0,
      step=0.5,
      format="%.2f",
  )

  col_add, col_clear = st.columns(2)
  with col_add:
    if st.button("Agregar vector", use_container_width=True, type="primary"):
      st.session_state.vectores.append({"x": float(x_val), "y": float(y_val)})

  with col_clear:
    if st.button("Limpiar plano", use_container_width=True):
      st.session_state.vectores = []
      st.rerun()

  st.divider()
  st.markdown(f"**Vectores activos:** {len(st.session_state.vectores)}")


# --- CÁLCULOS DE ÁLGEBRA LINEAL ---
def construir_tabla_vectores(lista_vectores: list[dict]) -> pd.DataFrame:
  filas = []
  for idx, v in enumerate(lista_vectores, start=1):
    x = float(v["x"])
    y = float(v["y"])
    magnitud = float(np.hypot(x, y))  # sqrt(x^2 + y^2)
    # Ángulo en grados respecto al eje X positivo en [0, 360)
    angulo_deg = float(np.degrees(np.arctan2(y, x)) % 360.0) if magnitud > 0 else 0.0
    filas.append({
        "Vector": f"v{idx}",
        "X": x,
        "Y": y,
        "Magnitud (||v||)": round(magnitud, 4),
        "Ángulo eje +X (°)": round(angulo_deg, 2),
    })
  return pd.DataFrame(filas)


df_vectores = construir_tabla_vectores(st.session_state.vectores)

# --- 2. VISUALIZACIÓN GRÁFICA ---
st.subheader("Plano Cartesiano 2D")

fig, ax = plt.subplots(figsize=(8, 6), dpi=150)

# Ejes principales cruzando por el origen (0, 0)
ax.axhline(0, color="#222222", linewidth=1.5, zorder=2)
ax.axvline(0, color="#222222", linewidth=1.5, zorder=2)

# Cuadrícula limpia
ax.grid(True, which="major", linestyle="--", linewidth=0.7, alpha=0.45, zorder=1)
ax.minorticks_on()
ax.grid(True, which="minor", linestyle=":", linewidth=0.4, alpha=0.25, zorder=1)

# Escala igual en ambos ejes para evitar deformación angular
ax.set_aspect("equal", adjustable="box")

if st.session_state.vectores:
  xs = [v["x"] for v in st.session_state.vectores] + [0.0]
  ys = [v["y"] for v in st.session_state.vectores] + [0.0]

  max_abs_x = max(abs(min(xs)), abs(max(xs)), 1.0)
  max_abs_y = max(abs(min(ys)), abs(max(ys)), 1.0)
  lim = max(max_abs_x, max_abs_y) * 1.25

  ax.set_xlim(-lim, lim)
  ax.set_ylim(-lim, lim)

  for idx, v in enumerate(st.session_state.vectores):
    x = float(v["x"])
    y = float(v["y"])
    color = PALETA[idx % len(PALETA)]

    # Flecha desde (0, 0) hasta (x, y)
    ax.annotate(
        "",
        xy=(x, y),
        xytext=(0.0, 0.0),
        arrowprops=dict(
            arrowstyle="-|>",
            color=color,
            lw=2.2,
            mutation_scale=15,
            shrinkA=0,
            shrinkB=0,
        ),
        zorder=3,
    )

    # Punto en la coordenada (x, y)
    ax.scatter(
        [x],
        [y],
        s=55,
        color=color,
        edgecolors="black",
        linewidths=0.9,
        zorder=4,
    )

    # Etiqueta con coordenadas (x, y) y nombre del vector
    offset = lim * 0.025
    ax.text(
        x + offset,
        y + offset,
        f"v{idx + 1} ({x:g}, {y:g})",
        fontsize=9,
        fontweight="bold",
        color=color,
        bbox=dict(
            boxstyle="round,pad=0.2",
            facecolor="white",
            edgecolor="none",
            alpha=0.75,
        ),
        zorder=5,
    )
else:
  ax.set_xlim(-5, 5)
  ax.set_ylim(-5, 5)
  ax.text(
      0,
      0.4,
      "Plano vacío — agrega un vector en la barra lateral",
      ha="center",
      va="center",
      fontsize=10,
      color="#555555",
  )

# Marcar el origen (0, 0)
ax.scatter([0.0], [0.0], s=30, color="#222222", zorder=4)
ax.set_xlabel("Eje X", fontsize=10.5, fontweight="bold")
ax.set_ylabel("Eje Y", fontsize=10.5, fontweight="bold")
ax.set_title("Vectores en el plano XY", fontsize=12, fontweight="bold", loc="left", pad=10)

fig.tight_layout()
st.pyplot(fig, use_container_width=False)

# --- 3. CÁLCULOS DE ÁLGEBRA LINEAL ---
st.subheader("Propiedades de los Vectores")

if not df_vectores.empty:
  st.dataframe(
      df_vectores,
      use_container_width=True,
      hide_index=True,
  )
else:
  st.info("No hay vectores en el plano actualmente.")
