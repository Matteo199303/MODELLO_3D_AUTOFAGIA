import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# Impostazioni di pagina avanzate per Streamlit Cloud
st.set_page_config(
    page_title="AUTOPHAGY VISION AI - Autofagia & K-Performance HUD 3D",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizzato per ottimizzare l'interfaccia utente su schermi cloud
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stMetric {
        background-color: #1f2937;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #374151;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🧠 Occhiali Sportivi AUTOPHAGY VISION AI: Autofagia & Fattore K")
st.write("""
Questo prototipo aggiornato mostra la variazione dell'**Autofagia (Y)** e del **Fattore K di Prestazione (Z)** proiettati in tempo reale sul visore **AUTOPHAGY VISION AI**:
1. **Sudore**: Glucosio e chetoni locali.
2. **Liquido Interstiziale**: Glucosio sistemico continuo.
3. **Tecnologie Ottiche**: Spettroscopia e ossigenazione.
4. **HRV (RMSSD)**: Efficienza del sistema nervoso autonomo e vagale.
5. **Microbiota**: Varietà batterica intestinal.
""")

# Sidebar per la configurazione dei parametri dei sensori
st.sidebar.header("⚙️ Configurazione Parametri")

sudore = st.sidebar.slider("1. Biosensori Sudore (Glucosio e Chetoni)", 0.0, 1.0, 0.7, 0.05)
interstiziale = st.sidebar.slider("2. Lettura Liquido Interstiziale (Glucosio sistemico)", 0.0, 1.0, 0.4, 0.05)
ottica = st.sidebar.slider("3. Tecnologie Ottiche (Spettroscopia/Ossigenazione)", 0.0, 1.0, 0.8, 0.05)
hrv = st.sidebar.slider("4. Monitoraggio HRV (RMSSD / Alta Frequenza)", 0.0, 1.0, 0.75, 0.05)
microbiota = st.sidebar.slider("5. Analisi del Microbiota (Varietà Batterica)", 0.0, 1.0, 0.65, 0.05)
gki = st.sidebar.slider("6. Rapporto Glucosio-Chetoni (GKI)", 0.0, 1.0, 0.8, 0.05)

# --- Logica Matematica del Modello ---
def calcola_parametri(s_sud, s_int, s_ott, s_hrv, s_mic, s_gki):
    autofagia = 0.2 * s_sud + 0.15 * (1.0 - s_int) + 0.15 * s_ott + 0.15 * s_hrv + 0.15 * s_mic + 0.2 * s_gki
    autofagia = np.clip(autofagia, 0.1, 1.0)
    k_ottimale = 1.0 - 4.0 * (autofagia - 0.6)**2
    k_ottimale = np.clip(k_ottimale, 0.1, 1.0)
    return k_ottimale, autofagia

k_res, auto_res = calcola_parametri(sudore, interstiziale, ottica, hrv, microbiota, gki)

# Visualizzazione dei KPI in alto
m1, m2 = st.columns(2)
with m1:
    st.metric(label="Livello di Autofagia Stimato (Y)", value=f"{auto_res*100:.1f}%")
with m2:
    st.metric(label="Fattore K di Performance (Z)", value=f"{k_res:.2f}")

# --- Creazione del Grafico Superficie 3D ---
passi = 50
indice_fisiologico = np.linspace(0.0, 1.0, passi)
X_grid, Y_grid = np.meshgrid(indice_fisiologico, np.linspace(0.1, 1.0, passi))
Z_K_grid = np.clip(1.0 - 4.0 * (Y_grid - 0.6)**2, 0.1, 1.0)

fig_5d = go.Figure()
fig_5d.add_trace(go.Surface(
    x=X_grid,
    y=Y_grid,
    z=Z_K_grid,
    colorscale='Plasma',
    colorbar=dict(title='Fattore K'),
    name='Spazio dei Parametri'
))

# Calcoliamo la traiettoria reale dell'utente
indice_corrente_combinato = (sudore + (1.0 - interstiziale) + ottica + hrv + microbiota) / 5.0

fig_5d.add_trace(go.Scatter3d(
    x=[indice_corrente_combinato],
    y=[auto_res],
    z=[k_res],
    mode='markers',
    marker=dict(size=10, color='cyan', symbol='diamond'),
    name='Stato Atleta AUTOPHAGY VISION AI'
))

fig_5d.update_layout(
    title='Mappa del Modello AUTOPHAGY VISION AI: K (Z) e Autofagia (Y) vs Parametri Combinati (X)',
    scene=dict(
        xaxis=dict(title='5 Parametri Combinati (X)'),
        yaxis=dict(title='Autofagia (Y)'),
        zaxis=dict(title='Fattore K (Z)', range=[0, 1.1])
    ),
    height=600
)

st.plotly_chart(fig_5d, use_container_width=True)
