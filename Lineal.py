import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Gráfica X vs Y", layout="wide")

st.title("Gráfica Interactiva de X a Y con Botones")
st.write("Usa los botones de X y Y a la izquierda para agregar puntos. La gráfica inicia en 0 con fondo negro y cuadrícula blanca.")

# Inicializar estado en (0, 0)
if "x_actual" not in st.session_state:
  st.session_state.x_actual = 0.0
if "y_actual" not in st.session_state:
  st.session_state.y_actual = 0.0
if "puntos" not in st.session_state:
  st.session_state.puntos = [{"X": 0.0, "Y": 0.0}]

col_izq, col_der = st.columns([1, 2], gap="large")

# --- COLUMNA IZQUIERDA: Botones para X y para Y ---
with col_izq:
  st.subheader("Controles de X y Y")

  paso_x = st.number_input("Incremento de X", min_value=0.0, value=1.0, step=0.5)
  paso_y = st.number_input("Incremento de Y", min_value=0.0, value=1.0, step=0.5)

  b_x, b_y = st.columns(2)
  with b_x:
    if st.button("Botón X (+)", use_container_width=True):
      st.session_state.x_actual = max(0.0, st.session_state.x_actual + paso_x)
      st.session_state.puntos.append({
          "X": st.session_state.x_actual,
          "Y": st.session_state.y_actual,
      })

  with b_y:
    if st.button("Botón Y (+)", use_container_width=True):
      st.session_state.y_actual = max(0.0, st.session_state.y_actual + paso_y)
      st.session_state.puntos.append({
          "X": st.session_state.x_actual,
          "Y": st.session_state.y_actual,
      })

  st.caption(f"Valor actual -> X: {st.session_state.x_actual:.2f} | Y: {st.session_state.y_actual:.2f}")

  if st.button("Reiniciar en (0, 0)", use_container_width=True):
    st.session_state.x_actual = 0.0
    st.session_state.y_actual = 0.0
    st.session_state.puntos = [{"X": 0.0, "Y": 0.0}]
    st.rerun()

df_puntos = pd.DataFrame(st.session_state.puntos)

# --- COLUMNA DERECHA: Gráfica de puntos ---
with col_der:
  st.subheader("Gráfica")

  fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
  fig.patch.set_facecolor("#000000")
  ax.set_facecolor("#000000")

  ax.spines["top"].set_visible(False)
  ax.spines["right"].set_visible(False)
  ax.spines["left"].set_color("#FFFFFF")
  ax.spines["bottom"].set_color("#FFFFFF")
  ax.spines["left"].set_linewidth(1.2)
  ax.spines["bottom"].set_linewidth(1.2)

  ax.scatter(
      df_puntos["X"],
      df_puntos["Y"],
      s=75,
      color="#00E5FF",
      edgecolors="#FFFFFF",
      linewidths=1.1,
      zorder=3,
  )

  max_x = max(float(df_puntos["X"].max()), 1.0)
  max_y = max(float(df_puntos["Y"].max()), 1.0)
  ax.set_xlim(left=0, right=max_x * 1.12)
  ax.set_ylim(bottom=0, top=max_y * 1.12)

  ax.grid(True, which="both", color="#FFFFFF", linestyle="--", linewidth=0.7, alpha=0.45, zorder=1)
  ax.set_xlabel("Variable X", color="#FFFFFF", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_ylabel("Variable Y", color="#FFFFFF", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_title("Relación entre X y Y", color="#FFFFFF", fontsize=12.5, fontweight="bold", loc="left", pad=12)
  ax.tick_params(axis="both", colors="#FFFFFF", labelsize=9.5)

  fig.tight_layout()
  st.pyplot(fig, use_container_width=True)
