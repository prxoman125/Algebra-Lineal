import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Configuración de la página en modo ancho
st.set_page_config(page_title="Gráfica X vs Y", layout="wide")

st.title("Gráfica Interactiva de X a Y")
st.write("Ingresa o edita los valores a la izquierda para actualizar la gráfica negra a la derecha. Ambos ejes inician en 0.")

col_izq, col_der = st.columns([1, 2], gap="large")

# Datos iniciales empezando en 0 como base
datos_iniciales = pd.DataFrame({
    "X": [0.0, 1.0, 2.0, 3.0],
    "Y": [0.0, 2.0, 4.0, 6.0],
})

# --- COLUMNA IZQUIERDA: Tabla de datos ---
with col_izq:
  st.subheader("Ingresa tus datos")
  df_editado = st.data_editor(
      datos_iniciales,
      num_rows="dynamic",
      use_container_width=True,
      column_config={
          "X": st.column_config.NumberColumn("Variable X", min_value=0.0, default=0.0, format="%.2f"),
          "Y": st.column_config.NumberColumn("Variable Y", min_value=0.0, default=0.0, format="%.2f"),
      },
  )

df_limpio = df_editado.dropna(subset=["X", "Y"]).sort_values(by="X")

# --- COLUMNA DERECHA: Gráfica de barras con fondo negro y cuadrícula blanca ---
with col_der:
  st.subheader("Gráfica")

  # Fondo negro para la figura y el área de trazado
  fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
  fig.patch.set_facecolor("#000000")
  ax.set_facecolor("#000000")

  # Bordes (spines) en blanco
  ax.spines["top"].set_visible(False)
  ax.spines["right"].set_visible(False)
  ax.spines["left"].set_color("#FFFFFF")
  ax.spines["bottom"].set_color("#FFFFFF")
  ax.spines["left"].set_linewidth(1.2)
  ax.spines["bottom"].set_linewidth(1.2)

  if not df_limpio.empty:
    # Ancho de barra proporcional para que no se encimen
    x_vals = df_limpio["X"].to_numpy()
    y_vals = df_limpio["Y"].to_numpy()

    if len(x_vals) > 1:
      diffs = pd.Series(x_vals).diff().dropna()
      positivos = diffs[diffs > 0]
      ancho_barra = float(positivos.min()) * 0.65 if not positivos.empty else 0.5
    else:
      ancho_barra = 0.5

    ax.bar(
        x_vals,
        y_vals,
        width=ancho_barra,
        color="#00E5FF",
        edgecolor="#FFFFFF",
        linewidth=0.8,
        zorder=3,
    )

    max_x = max(float(df_limpio["X"].max()) + ancho_barra, 1.0)
    max_y = max(float(df_limpio["Y"].max()), 1.0)
    ax.set_xlim(left=0, right=max_x * 1.1)
    ax.set_ylim(bottom=0, top=max_y * 1.15)
  else:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

  # Cuadrícula blanca y textos legibles sobre fondo negro
  ax.grid(True, which="both", color="#FFFFFF", linestyle="--", linewidth=0.7, alpha=0.45, zorder=1)
  ax.set_xlabel("Variable X", color="#FFFFFF", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_ylabel("Variable Y", color="#FFFFFF", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_title("Relación entre X y Y", color="#FFFFFF", fontsize=12.5, fontweight="bold", loc="left", pad=12)
  ax.tick_params(axis="both", colors="#FFFFFF", labelsize=9.5)

  fig.tight_layout()
  st.pyplot(fig, use_container_width=True)
