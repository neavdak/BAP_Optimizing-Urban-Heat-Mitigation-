import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.express as px
import matplotlib.pyplot as plt
from matplotlib import cm
import joblib
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.simulate import simulate_interventions

# Set page config for premium dark UI
st.set_page_config(page_title="Urban Heat AI Command Center", layout="wide", initial_sidebar_state="expanded")

# Inject Custom CSS for Premium Design
st.markdown("""
<style>
    .reportview-container {
        background: #0E1117;
    }
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    h1, h2, h3 {
        color: #E2E8F0;
        font-family: 'Inter', sans-serif;
    }
    .stSlider > div > div > div > div {
        background: linear-gradient(to right, #3b82f6, #8b5cf6);
    }
    .metric-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #38bdf8;
    }
    .metric-label {
        font-size: 1rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-delta {
        font-size: 1.2rem;
        color: #4ade80;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌐 Urban Heat AI Command Center")
st.markdown("Geospatial analysis of urban heat islands and AI-driven cooling simulations. Centered on Bengaluru.")

@st.cache_data
def load_base_data():
    return pd.read_csv("data/raw/mock_city_data.csv")

@st.cache_resource
def load_model():
    return joblib.load("models/rf_heat_model.joblib")

base_df = load_base_data()
model = load_model()

grid_size = int(np.sqrt(len(base_df)))
lat_min, lat_max = base_df['Lat'].min(), base_df['Lat'].max()
lon_min, lon_max = base_df['Lon'].min(), base_df['Lon'].max()

# Sidebar controls
st.sidebar.markdown("### 🎛️ Intervention Controls")
st.sidebar.markdown("Drag sliders to simulate city-wide policies.")

ndvi_boost = st.sidebar.slider("🌿 Urban Greening (+NDVI)", 0.0, 0.5, 0.0, step=0.05)
ndbi_reduction = st.sidebar.slider("🏢 Concrete Reduction (-NDBI)", 0.0, 0.5, 0.0, step=0.05)
albedo_boost = st.sidebar.slider("⚪ Cool Roofs (+Albedo)", 0.0, 0.5, 0.0, step=0.05)

# Simulate
if ndvi_boost > 0 or ndbi_reduction > 0 or albedo_boost > 0:
    sim_df = simulate_interventions(base_df, ndvi_boost, ndbi_reduction, albedo_boost)
else:
    sim_df = base_df.copy()
    sim_df['Simulated_LST'] = sim_df['LST']
    sim_df['Temperature_Reduction'] = 0.0

avg_base = base_df['LST'].mean()
avg_sim = sim_df['Simulated_LST'].mean()
max_base = base_df['LST'].max()
max_sim = sim_df['Simulated_LST'].max()

# Premium Metrics Layout
st.markdown("<br>", unsafe_allow_html=True)
col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Average City Temp</div>
        <div class="metric-value">{avg_sim:.1f}°C</div>
        <div class="metric-delta">{(avg_sim - avg_base):.2f}°C ↓</div>
    </div>
    """, unsafe_allow_html=True)
with col_m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Peak Hotspot Temp</div>
        <div class="metric-value">{max_sim:.1f}°C</div>
        <div class="metric-delta">{(max_sim - max_base):.2f}°C ↓</div>
    </div>
    """, unsafe_allow_html=True)
with col_m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Energy Savings Est.</div>
        <div class="metric-value">{abs((avg_sim - avg_base)*12):.1f}%</div>
        <div class="metric-delta">Cooling Load Reduced</div>
    </div>
    """, unsafe_allow_html=True)
st.markdown("<br><br>", unsafe_allow_html=True)

# Helper function to generate colored image overlays for Folium
def create_color_overlay(data_array, cmap_name='inferno'):
    norm = plt.Normalize(vmin=base_df['LST'].min()-2, vmax=base_df['LST'].max())
    cmap = cm.get_cmap(cmap_name)
    colored_data = cmap(norm(data_array))
    return colored_data

col_map1, col_map2 = st.columns(2)

center_lat = (lat_min + lat_max) / 2
center_lon = (lon_min + lon_max) / 2

with col_map1:
    st.markdown("### 🛰️ Baseline Satellite LST")
    m1 = folium.Map(location=[center_lat, center_lon], zoom_start=12, tiles="CartoDB dark_matter")
    lst_matrix = base_df['LST'].values.reshape((grid_size, grid_size))
    img1 = create_color_overlay(lst_matrix, 'inferno')
    
    folium.raster_layers.ImageOverlay(
        image=img1,
        bounds=[[lat_min, lon_min], [lat_max, lon_max]],
        opacity=0.7,
        interactive=True,
        cross_origin=False,
    ).add_to(m1)
    
    st_folium(m1, width=700, height=500, key="map1")

with col_map2:
    st.markdown("### 🔮 Simulated Target LST")
    m2 = folium.Map(location=[center_lat, center_lon], zoom_start=12, tiles="CartoDB dark_matter")
    sim_lst_matrix = sim_df['Simulated_LST'].values.reshape((grid_size, grid_size))
    img2 = create_color_overlay(sim_lst_matrix, 'inferno')
    
    folium.raster_layers.ImageOverlay(
        image=img2,
        bounds=[[lat_min, lon_min], [lat_max, lon_max]],
        opacity=0.7,
        interactive=True,
        cross_origin=False,
    ).add_to(m2)
    
    st_folium(m2, width=700, height=500, key="map2")

# Feature Importance Chart at bottom
st.divider()
st.markdown("### 📊 AI Driver Analysis")
importances = model.feature_importances_
features = ['Vegetation (NDVI)', 'Built-up (NDBI)', 'Albedo', 'Water Proximity']
imp_df = pd.DataFrame({'Feature': features, 'Importance': importances}).sort_values(by='Importance', ascending=True)

fig = px.bar(imp_df, x='Importance', y='Feature', orientation='h', 
             color='Importance', color_continuous_scale='Blues')
fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color='white')
st.plotly_chart(fig, use_container_width=True)

