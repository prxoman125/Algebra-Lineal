import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import time

# Configuración de la página
st.set_page_config(page_title="Simulador de Portería - 24 FPS", layout="wide")

st.title("⚽ Simulador de Tiro a Portería (24 FPS)")
st.write("Dos vistas independientes sincronizadas que se reproducen al mismo tiempo.")

# --- BARRA LATERAL (CONTROLES) ---
st.sidebar.header("1. Dimensiones de la Portería")
ancho_porteria = st.sidebar.slider("Ancho (m)", min_value=2.0, max_value=10.0, value=7.32, step=0.1)
alto_porteria = st.sidebar.slider("Alto (m)", min_value=1.5, max_value=4.0, value=2.44, step=0.1)
profundidad_porteria = 2.0

st.sidebar.header("2. Coordenadas del Balón (Destino)")
coord_x = st.sidebar.slider("Coordenada X (Ancho, 0 = centro)", -6.0, 6.0, 2.0, 0.1)
coord_z = st.sidebar.slider("Coordenada Z (Altura desde el suelo)", 0.0, 5.0, 1.5, 0.1)
coord_y = st.sidebar.slider("Coordenada Y (Profundidad hacia la red)", -5.0, 4.0, 0.5, 0.1)

st.sidebar.header("3. Configuración del Tiro y Animación")
origen_y = st.sidebar.slider("Distancia de tiro (m)", min_value=5.0, max_value=20.0, value=11.0, step=1.0)
duracion_seg = st.sidebar.slider("Duración del tiro (segundos)", min_value=0.8, max_value=3.0, value=1.5, step=0.1)
fps = 24

iniciar = st.sidebar.button("▶️ Lanzar Balón (Ambas Vistas)", use_container_width=True, type="primary")

# --- FUNCIONES SEPARADAS PARA CADA VISTA ---

def crear_vista_frontal(x_act, y_act, z_act, tray_x, tray_z):
    fig, ax = plt.subplots(figsize=(6.5, 4.8), dpi=100)
    fig.patch.set_facecolor('#f8f9fa')
    
    ax.set_title("Vista Frontal (Desde el tirador)", fontsize=13, fontweight="bold", pad=10)
    ax.set_xlim(-ancho_porteria/2 - 2.5, ancho_porteria/2 + 2.5)
    ax.set_ylim(-0.6, alto_porteria + 2.2)
    ax.set_xlabel("Ancho - X (m)", fontsize=10)
    ax.set_ylabel("Altura - Z (m)", fontsize=10)
    ax.set_aspect('equal')
    
    # Cielo y césped con mejor estética
    ax.set_facecolor('#e3f2fd')
    ax.fill_between([-20, 20], -1, 0, color='#388e3c', zorder=0)
    ax.axhline(0, color='#1b5e20', linewidth=2.5, zorder=1)
    
    # Portería (Fondo interior y red)
    fondo_porteria = patches.Rectangle(
        (-ancho_porteria/2, 0), ancho_porteria, alto_porteria,
        facecolor='#ffffff', alpha=0.45, zorder=1
    )
    ax.add_patch(fondo_porteria)
    
    # Malla de la red
    for x_net in np.linspace(-ancho_porteria/2, ancho_porteria/2, 14):
        ax.plot([x_net, x_net], [0, alto_porteria], color='#78909c', linestyle='-', linewidth=0.6, alpha=0.7, zorder=2)
    for z_net in np.linspace(0, alto_porteria, 7):
        ax.plot([-ancho_porteria/2, ancho_porteria/2], [z_net, z_net], color='#78909c', linestyle='-', linewidth=0.6, alpha=0.7, zorder=2)
        
    # Postes y travesaño gruesos
    postes = patches.Rectangle(
        (-ancho_porteria/2, 0), ancho_porteria, alto_porteria,
        linewidth=5, edgecolor='#212121', facecolor='none', zorder=3
    )
    ax.add_patch(postes)
    
    # Sombra del balón en el suelo (da sensación de altura 3D)
    radio_sombra = max(0.1, 0.35 - (z_act * 0.04))
    sombra = patches.Ellipse((x_act, 0), width=radio_sombra*2, height=0.12, color='black', alpha=0.25, zorder=2)
    ax.add_patch(sombra)
    
    # Trayectoria y objetivo
    ax.plot(tray_x, tray_z, color='#e53935', linestyle='--', linewidth=1.8, alpha=0.8, zorder=4)
    ax.scatter(coord_x, coord_z, color='#d32f2f', marker='x', s=90, linewidths=2.5, zorder=5)
    
    # Balón (tamaño dinámico por perspectiva)
    tamano_balon = max(90, 380 - (y_act + origen_y) * 14)
    ax.scatter(x_act, z_act, color='#ffffff', edgecolor='#212121', linewidth=2, s=tamano_balon, zorder=6)
    
    ax.grid(True, linestyle=':', alpha=0.4)
    plt.tight_layout()
    return fig


def crear_vista_superior(x_act, y_act, z_act, tray_x, tray_y):
    fig, ax = plt.subplots(figsize=(6.5, 4.8), dpi=100)
    fig.patch.set_facecolor('#f8f9fa')
    
    ax.set_title("Vista Superior (Desde arriba)", fontsize=13, fontweight="bold", pad=10)
    ax.set_xlim(-ancho_porteria/2 - 2.5, ancho_porteria/2 + 2.5)
    ax.set_ylim(-origen_y - 1.5, profundidad_porteria + 1.5)
    ax.set_xlabel("Ancho - X (m)", fontsize=10)
    ax.set_ylabel("Distancia / Profundidad - Y (m)", fontsize=10)
    ax.set_aspect('equal')
    
    # Césped con franjas tipo estadio
    ax.set_facecolor('#4caf50')
    for y_franja in np.arange(-22, 6, 3):
        ax.axhspan(y_franja, y_franja + 1.5, color='#43a047', zorder=0)
        
    # Área de meta y línea de gol
    ax.axhline(0, color='white', linewidth=3, zorder=1)
    caja_area = patches.Rectangle((-ancho_porteria/2 - 1.5, -5.5), ancho_porteria + 3.0, 5.5, 
                                  linewidth=2, edgecolor='white', facecolor='none', zorder=1)
    ax.add_patch(caja_area)
    
    # Portería (vista superior)
    porteria_top = patches.Rectangle(
        (-ancho_porteria/2, 0), ancho_porteria, profundidad_porteria,
        linewidth=3.5, edgecolor='#212121', facecolor='#eceff1', alpha=0.75, zorder=2
    )
    ax.add_patch(porteria_top)
    
    # Punto de tiro (origen)
    ax.scatter(0, -origen_y, color='#1565c0', s=110, edgecolor='white', linewidth=1.5, zorder=4)
    
    # Trayectoria y objetivo
    ax.plot(tray_x, tray_y, color='#ff5252', linestyle='--', linewidth=1.8, alpha=0.85, zorder=4)
    ax.scatter(coord_x, coord_y, color='#d32f2f', marker='x', s=90, linewidths=2.5, zorder=5)
    
    # Sombra desplazada según altura del balón
    ax.scatter(x_act + z_act * 0.08, y_act - z_act * 0.08, color='black', alpha=0.2, s=110, zorder=5)
    
    # Balón (se hace ligeramente más grande cuando sube en el aire)
    tamano_top = 130 + (z_act * 35)
    ax.scatter(x_act, y_act, color='#ffffff', edgecolor='#212121', linewidth=2, s=tamano_top, zorder=6)
    
    ax.grid(True, linestyle=':', color='white', alpha=0.35)
    plt.tight_layout()
    return fig


# --- LAYOUT CON DOS CONTENEDORES SEPARADOS ---
col1, col2 = st.columns(2)
with col1:
    slot_frontal = st.empty()
with col2:
    slot_superior = st.empty()

slot_mensaje = st.empty()

# --- CÁLCULO DE TRAYECTORIA (24 FPS) ---
total_frames = int(duracion_seg * fps)
intervalo_frame = 1.0 / fps

t = np.linspace(0, 1, total_frames)
x_vals = 0 + (coord_x - 0) * t
y_vals = -origen_y + (coord_y - (-origen_y)) * t
altura_arco = 1.6
z_vals = (0 + (coord_z - 0) * t) + altura_arco * np.sin(np.pi * t)

# Lógica de gol
es_gol = (-ancho_porteria/2 <= coord_x <= ancho_porteria/2) and (0 <= coord_z <= alto_porteria) and (coord_y >= 0)

# --- REPRODUCCIÓN SINCRONIZADA ---
if iniciar:
    for i in range(total_frames):
        inicio_frame = time.perf_counter()
        
        # Generamos y enviamos ambas figuras por separado en el mismo frame
        fig_f = crear_vista_frontal(x_vals[i], y_vals[i], z_vals[i], x_vals[:i+1], z_vals[:i+1])
        fig_s = crear_vista_superior(x_vals[i], y_vals[i], z_vals[i], x_vals[:i+1], y_vals[:i+1])
        
        slot_frontal.pyplot(fig_f)
        slot_superior.pyplot(fig_s)
        
        # Liberar memoria inmediatamente
        plt.close(fig_f)
        plt.close(fig_s)
        
        # Sincronización precisa a 24 FPS
        tiempo_transcurrido = time.perf_counter() - inicio_frame
        tiempo_espera = intervalo_frame - tiempo_transcurrido
        if tiempo_espera > 0:
            time.sleep(tiempo_espera)
            
    if es_gol:
        slot_mensaje.success("🎯 **¡GOL!** El balón entró dentro de los límites de la portería.")
    else:
        slot_mensaje.warning("❌ **FALLO.** El balón no entró en la portería.")
else:
    # Estado inicial estático en ambos contenedores
    fig_f = crear_vista_frontal(0, -origen_y, 0, [0], [0])
    fig_s = crear_vista_superior(0, -origen_y, 0, [0], [-origen_y])
    
    slot_frontal.pyplot(fig_f)
    slot_superior.pyplot(fig_s)
    
    plt.close(fig_f)
    plt.close(fig_s)
    slot_mensaje.info("Presiona **'▶️ Lanzar Balón (Ambas Vistas)'** para reproducir la animación a 24 FPS.")
