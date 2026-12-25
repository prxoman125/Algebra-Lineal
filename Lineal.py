import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import time

# Configuración de la página
st.set_page_config(page_title="Simulador de Portería", layout="wide")

st.title("⚽ Simulador de Tiro a Portería")
st.write("Ajusta las dimensiones de la portería y las coordenadas donde caerá el balón para ver la animación en ambas vistas.")

# --- BARRA LATERAL (CONTROLES) ---
st.sidebar.header("1. Dimensiones de la Portería")
ancho_porteria = st.sidebar.slider("Ancho de la portería (m)", min_value=2.0, max_value=10.0, value=7.32, step=0.1)
alto_porteria = st.sidebar.slider("Alto de la portería (m)", min_value=1.5, max_value=4.0, value=2.44, step=0.1)
profundidad_porteria = 2.0  # Profundidad estándar de la red

st.sidebar.header("2. Coordenadas del Balón (Destino)")
# X = izquierda/derecha, Y = profundidad (distancia), Z = altura
coord_x = st.sidebar.slider("Coordenada X (Ancho, 0 es el centro)", -6.0, 6.0, 2.0, 0.1)
coord_z = st.sidebar.slider("Coordenada Z (Altura desde el suelo)", 0.0, 5.0, 1.5, 0.1)
coord_y = st.sidebar.slider("Coordenada Y (Profundidad hacia la red)", -5.0, 4.0, 0.5, 0.1)

st.sidebar.header("3. Origen del Tiro")
origen_y = st.sidebar.slider("Distancia de tiro (m)", min_value=5.0, max_value=20.0, value=11.0, step=1.0)

iniciar = st.sidebar.button("▶️ Lanzar Balón", use_container_width=True)

# --- FUNCIÓN PARA DIBUJAR LAS VISTAS ---
def dibujar_escena(x_actual, y_actual, z_actual, tray_x, tray_y, tray_z):
    fig, (ax_front, ax_top) = plt.subplots(1, 2, figsize=(12, 5))
    
    # ----------------------------------------
    # 1. VISTA FRONTAL (Ejes X y Z)
    # ----------------------------------------
    ax_front.set_title("Vista Frontal (Desde el tirador)", fontsize=14, fontweight="bold")
    ax_front.set_xlim(-ancho_porteria/2 - 3, ancho_porteria/2 + 3)
    ax_front.set_ylim(-0.5, alto_porteria + 2.5)
    ax_front.set_xlabel("Ancho - X (m)")
    ax_front.set_ylabel("Altura - Z (m)")
    ax_front.set_aspect('equal')
    
    # Césped
    ax_front.axhline(0, color="green", linewidth=3)
    ax_front.fill_between([-15, 15], -1, 0, color="#c8e6c9")
    
    # Portería (Postes y travesaño)
    rect_porteria = patches.Rectangle(
        (-ancho_porteria/2, 0), ancho_porteria, alto_porteria,
        linewidth=4, edgecolor='black', facecolor='#e3f2fd', alpha=0.5, zorder=2
    )
    ax_front.add_patch(rect_porteria)
    
    # Red (líneas decorativas)
    for x_net in np.linspace(-ancho_porteria/2, ancho_porteria/2, 10):
        ax_front.plot([x_net, x_net], [0, alto_porteria], color='gray', linestyle=':', linewidth=0.8, zorder=1)
    for z_net in np.linspace(0, alto_porteria, 5):
        ax_front.plot([-ancho_porteria/2, ancho_porteria/2], [z_net, z_net], color='gray', linestyle=':', linewidth=0.8, zorder=1)

    # Trayectoria y punto destino
    ax_front.plot(tray_x, tray_z, color='red', linestyle='--', alpha=0.6, zorder=3)
    ax_front.scatter(coord_x, coord_z, color='red', marker='x', s=80, label='Objetivo', zorder=4)
    
    # Balón (tamaño variable para simular profundidad)
    tamano_balon = max(80, 300 - (y_actual + origen_y) * 10)
    ax_front.scatter(x_actual, z_actual, color='white', edgecolor='black', linewidth=2, s=tamano_balon, zorder=5)
    ax_front.grid(True, linestyle='--', alpha=0.3)

    # ----------------------------------------
    # 2. VISTA SUPERIOR (Ejes X y Y)
    # ----------------------------------------
    ax_top.set_title("Vista Superior (Desde arriba)", fontsize=14, fontweight="bold")
    ax_top.set_xlim(-ancho_porteria/2 - 3, ancho_porteria/2 + 3)
    ax_top.set_ylim(-origen_y - 2, profundidad_porteria + 2)
    ax_top.set_xlabel("Ancho - X (m)")
    ax_top.set_ylabel("Distancia / Profundidad - Y (m)")
    ax_top.set_aspect('equal')
    
    # Fondo de césped
    ax_top.set_facecolor('#e8f5e9')
    
    # Línea de gol
    ax_top.axhline(0, color='white', linewidth=3)
    
    # Portería (vista desde arriba)
    rect_top = patches.Rectangle(
        (-ancho_porteria/2, 0), ancho_porteria, profundidad_porteria,
        linewidth=3, edgecolor='black', facecolor='#cfd8dc', alpha=0.7, zorder=2
    )
    ax_top.add_patch(rect_top)
    
    # Punto de tiro (origen)
    ax_top.scatter(0, -origen_y, color='blue', s=100, label='Origen', zorder=4)
    
    # Trayectoria y punto destino
    ax_top.plot(tray_x, tray_y, color='red', linestyle='--', alpha=0.6, zorder=3)
    ax_top.scatter(coord_x, coord_y, color='red', marker='x', s=80, label='Objetivo', zorder=4)
    
    # Balón
    ax_top.scatter(x_actual, y_actual, color='white', edgecolor='black', linewidth=2, s=150, zorder=5)
    ax_top.grid(True, linestyle='--', alpha=0.3)
    
    plt.tight_layout()
    return fig

# --- LÓGICA DE RESULTADO (¿FUE GOL?) ---
es_gol = (-ancho_porteria/2 <= coord_x <= ancho_porteria/2) and (0 <= coord_z <= alto_porteria) and (coord_y >= 0)

# Contenedor dinámico para la gráfica y el mensaje
placeholder_grafica = st.empty()
placeholder_mensaje = st.empty()

# --- ANIMACIÓN ---
pasos = 30
# Generación de la trayectoria (parábola en Z para darle efecto de tiro real)
t = np.linspace(0, 1, pasos)
x_vals = 0 + (coord_x - 0) * t
y_vals = -origen_y + (coord_y - (-origen_y)) * t
# Curva parabólica (altura extra en medio del vuelo)
altura_arco = 1.5
z_vals = (0 + (coord_z - 0) * t) + altura_arco * np.sin(np.pi * t)

if iniciar:
    for i in range(pasos):
        fig = dibujar_escena(x_vals[i], y_vals[i], z_vals[i], x_vals[:i+1], y_vals[:i+1], z_vals[:i+1])
        placeholder_grafica.pyplot(fig)
        plt.close(fig) # Liberar memoria
        time.sleep(0.03)
    
    if es_gol:
        placeholder_mensaje.success("🎯 **¡GOL!** El balón entró en la portería.")
    else:
        placeholder_mensaje.warning("❌ **FALLO.** El balón no entró dentro de los límites de la portería.")
else:
    # Mostrar estado inicial estático
    fig = dibujar_escena(0, -origen_y, 0, [0], [-origen_y], [0])
    placeholder_grafica.pyplot(fig)
    plt.close(fig)
    placeholder_mensaje.info("Presiona **'▶️ Lanzar Balón'** en la barra lateral para iniciar la animación.")
