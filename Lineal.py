import random
import streamlit as st

st.title("Práctica de Álgebra Lineal")
st.write("Resuelve la operación e ingresa los valores resultantes de **X** y **Y**.")


# Función para crear un nuevo ejercicio aleatorio
def nuevo_ejercicio():
  tipo = random.choice(["suma", "escalar"])
  st.session_state.tipo = tipo
  st.session_state.v1 = (random.randint(-5, 10), random.randint(-5, 10))
  st.session_state.v2 = (random.randint(-5, 10), random.randint(-5, 10))
  st.session_state.escalar = random.randint(2, 6)
  st.session_state.resultado_mostrado = False


# Generar el primer ejercicio al abrir la app
if "tipo" not in st.session_state:
  nuevo_ejercicio()

# Mostrar el ejercicio actual
st.subheader("Resuelve:")

if st.session_state.tipo == "suma":
  x1, y1 = st.session_state.v1
  x2, y2 = st.session_state.v2
  correct_x = x1 + x2
  correct_y = y1 + y2

  st.latex(
      rf"\begin{{pmatrix}} {x1} \\ {y1} \end{{pmatrix}} + \begin{{pmatrix}}"
      rf" {x2} \\ {y2} \end{{pmatrix}} = \begin{{pmatrix}} X \\ Y \end{{pmatrix}}"
  )
else:
  k = st.session_state.escalar
  x1, y1 = st.session_state.v1
  correct_x = k * x1
  correct_y = k * y1

  st.latex(
      rf"{k} \cdot \begin{{pmatrix}} {x1} \\ {y1} \end{{pmatrix}} ="
      r" \begin{pmatrix} X \\ Y \end{pmatrix}"
  )

st.divider()

# Inputs para la respuesta del usuario
col1, col2 = st.columns(2)
with col1:
  resp_x = st.number_input("Tu valor para X", value=0, step=1)
with col2:
  resp_y = st.number_input("Tu valor para Y", value=0, step=1)

# Botones de acción
col_btn1, col_btn2 = st.columns(2)

with col_btn1:
  if st.button("Comprobar respuesta", type="primary"):
    if resp_x == correct_x and resp_y == correct_y:
      st.success(f"¡Correcto! El resultado es ({correct_x}, {correct_y}).")
    else:
      st.error(
          f"Incorrecto. Intenta de nuevo o revisa tus cálculos. (Esperaba X ="
          f" {correct_x}, Y = {correct_y})"
      )

with col_btn2:
  st.button("Nuevo ejercicio", on_click=nuevo_ejercicio)
