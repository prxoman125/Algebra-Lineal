import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

# Configuración de la página en modo ancho para aprovechar las dos columnas
st.set_page_config(page_title="Gráfica X vs Y", layout="wide")

st.title("Gráfica Interactiva de X a Y")
st.write("Edita o agrega los valores a la izquierda para actualizar la gráfica a la derecha. Ambos ejes comienzan en 0.")

# Crear dos columnas (izquierda más compacta para la tabla, derecha más amplia para la gráfica)
col_izq, col_der = st.columns([1, 2])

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
      num_rows="dynamic",  # Permite agregar y eliminar filas
      use_container_width=True,
      column_config={
          "X": st.column_config.NumberColumn("Variable X", min_value=0.0, default=0.0, format="%.2f"),
          "Y": st.column_config.NumberColumn("Variable Y", min_value=0.0, default=0.0, format="%.2f"),
      },
  )

# Limpiar filas vacías y ordenar por X
df_limpio = df_editado.dropna(subset=["X", "Y"]).sort_values(by="X")

# --- COLUMNA DERECHA: Gráfica ---
with col_der:
  st.subheader("Gráfica")
  fig, ax = plt.subplots(figsize=(8, 5))

  if not df_limpio.empty:
    ax.plot(df_limpio["X"], df_limpio["Y"], marker="o", color="#1f77b4", linewidth=2)

    # Fijar el origen en (0, 0) y añadir un pequeño margen superior
    max_x = max(df_limpio["X"].max(), 1.0)
    max_y = max(df_limpio["Y"].max(), 1.0)
    ax.set_xlim(left=0, right=max_x * 1.1)
    ax.set_ylim(bottom=0, top=max_y * 1.1)
  else:
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

  ax.set_xlabel("X")
  ax.set_ylabel("Y")
  ax.set_title("Relación entre X y Y")
  ax.grid(True, linestyle="--", alpha=0.6)

  # Mostrar la gráfica en Streamlit
  st.pyplot(fig)
