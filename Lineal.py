import streamlit as st

st.title("Mi primer vector en Streamlit")
st.write("Ingresa los valores de **X** y **Y** para ver tu vector:")

# Columnas para poner los inputs lado a lado
col1, col2 = st.columns(2)

with col1:
    x = st.number_input("Valor de X", value=4, step=1)

with col2:
    y = st.number_input("Valor de Y", value=5, step=1)

st.divider()

# Mostrar el vector dentro de paréntesis
st.subheader("Tu vector es:")

# En forma de columna (la más común en álgebra lineal)
st.latex(rf"\vec{{v}} = \begin{{pmatrix}} {x} \\ {y} \end{{pmatrix}}")

# Opcional: también en forma de fila
st.write(f"En forma de fila: **({x}, {y})**")
