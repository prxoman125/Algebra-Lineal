import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Gráfica X vs Y", layout="wide")

st.title("Gráfica de Puntos X y Y")
st.write("Escribe los valores de X y Y a la izquierda para colocarlos automáticamente en la gráfica a la derecha.")

# Inicializar estado con el punto base (0, 0)
if "puntos" not in st.session_state:
  st.session_state.puntos = [{"X": 0.0, "Y": 0.0}]
if "ultimo_par" not in st.session_state:
  st.session_state.ultimo_par = (0.0, 0.0)

col_izq, col_der = st.columns([1, 2], gap="large")

# --- COLUMNA IZQUIERDA: Valores de X, Y y botón Reiniciar ---
with col_izq:
  st.subheader("Valores")

  val_x = st.number_input("Valor de X", min_value=0.0, value=0.0, step=1.0, key="input_x")
  val_y = st.number_input("Valor de Y", min_value=0.0, value=0.0, step=1.0, key="input_y")

  par_actual = (float(val_x), float(val_y))

  # Colocar automáticamente si cambia el par (X, Y) y no es (0, 0) duplicado
  if par_actual != st.session_state.ultimo_par:
    st.session_state.ultimo_par = par_actual
    if par_actual != (0.0, 0.0):
      st.session_state.puntos.append({"X": par_actual[0], "Y": par_actual[1]})

  if st.button("Reiniciar", use_container_width=True):
    st.session_state.puntos = [{"X": 0.0, "Y": 0.0}]
    st.session_state.ultimo_par = (0.0, 0.0)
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
      s=80,
      color="#00E5FF",
      edgecolors="#FFFFFF",
      linewidths=1.2,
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
