import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Configuración de la página en modo ancho
st.set_page_config(page_title="Gráfica X vs Y", layout="wide")

st.title("Gráfica Interactiva de X a Y")
st.write("Edita o agrega los valores a la izquierda para actualizar la gráfica a la derecha. Ambos ejes comienzan en 0.")

col_izq, col_der = st.columns([1, 2], gap="large")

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

# --- COLUMNA DERECHA: Gráfica con mejor estructura visual ---
with col_der:
  st.subheader("Gráfica")
  fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)

  # Eliminar bordes superior y derecho
  ax.spines["top"].set_visible(False)
  ax.spines["right"].set_visible(False)
  ax.spines["left"].set_linewidth(1.1)
  ax.spines["bottom"].set_linewidth(1.1)

  if not df_limpio.empty:
    ax.plot(
        df_limpio["X"],
        df_limpio["Y"],
        marker="o",
        markersize=7,
        markerfacecolor="#1f77b4",
        markeredgecolor="white",
        markeredgewidth=1.2,
        color="#1f77b4",
        linewidth=2.2,
        zorder=3,
    )

    max_x = max(float(df_limpio["X"].max()), 1.0)
    max_y = max(float(df_limpio["Y"].max()), 1.0)
    ax.set_xlim(left=0, right=max_x * 1.12)
    ax.set_ylim(bottom=0, top=max_y * 1.12)
  else:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

  ax.set_xlabel("Variable X", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_ylabel("Variable Y", fontsize=10.5, fontweight="bold", labelpad=8)
  ax.set_title("Relación entre X y Y", fontsize=12.5, fontweight="bold", loc="left", pad=12)
  ax.tick_params(axis="both", labelsize=9.5)
  ax.grid(True, linestyle="--", linewidth=0.7, alpha=0.35, zorder=1)

  fig.tight_layout()
  st.pyplot(fig, use_container_width=True)
