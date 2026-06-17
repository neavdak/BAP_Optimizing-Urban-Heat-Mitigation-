from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import numpy as np
import joblib
import sys
import os
import io
import base64
import matplotlib.pyplot as plt
from matplotlib import cm

# Add parent path to access simulate.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.simulate import simulate_interventions

app = FastAPI(title="Urban Heat Mitigation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DF = None
MODEL = None
SCALER = None

@app.on_event("startup")
def load_assets():
    global BASE_DF, MODEL, SCALER
    try:
        BASE_DF = pd.read_csv("data/raw/mock_city_data.csv")
        MODEL = joblib.load("models/rf_heat_model.joblib")
        SCALER = joblib.load("data/processed/scaler.joblib")
    except Exception as e:
        print(f"Error loading assets: {e}")

def create_heatmap_base64(data_array, cmap_name='inferno'):
    """Converts a 2D numpy array into a base64 PNG string for web rendering."""
    norm = plt.Normalize(vmin=BASE_DF['LST'].min()-2, vmax=BASE_DF['LST'].max())
    cmap = cm.get_cmap(cmap_name)
    colored_data = cmap(norm(data_array))
    
    # Create image
    fig, ax = plt.subplots(figsize=(4,4), dpi=100)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.axis('off')
    ax.imshow(colored_data, aspect='auto')
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', transparent=True, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    buf.seek(0)
    return "data:image/png;base64," + base64.b64encode(buf.read()).decode('utf-8')

class SimulationRequest(BaseModel):
    ndvi_boost: float
    ndbi_reduction: float
    albedo_boost: float

@app.get("/api/baseline")
def get_baseline():
    if BASE_DF is None: return {"error": "Data not loaded"}
    
    grid_size = int(np.sqrt(len(BASE_DF)))
    lst_matrix = BASE_DF['LST'].values.reshape((grid_size, grid_size))
    img_b64 = create_heatmap_base64(lst_matrix, 'inferno')
    
    return {
        "bounds": [
            [BASE_DF['Lat'].min(), BASE_DF['Lon'].min()],
            [BASE_DF['Lat'].max(), BASE_DF['Lon'].max()]
        ],
        "image": img_b64,
        "avg_temp": float(BASE_DF['LST'].mean()),
        "max_temp": float(BASE_DF['LST'].max())
    }

@app.post("/api/simulate")
def run_simulation(req: SimulationRequest):
    if BASE_DF is None: return {"error": "Data not loaded"}
        
    sim_df = simulate_interventions(
        BASE_DF, 
        ndvi_boost=req.ndvi_boost, 
        ndbi_reduction=req.ndbi_reduction, 
        albedo_boost=req.albedo_boost
    )
    
    grid_size = int(np.sqrt(len(sim_df)))
    lst_matrix = sim_df['Simulated_LST'].values.reshape((grid_size, grid_size))
    img_b64 = create_heatmap_base64(lst_matrix, 'inferno')
    
    return {
        "image": img_b64,
        "avg_temp": float(sim_df['Simulated_LST'].mean()),
        "max_temp": float(sim_df['Simulated_LST'].max())
    }
