import os
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter

def generate_mock_city_data(grid_size=100, save_path="data/raw/mock_city_data.csv"):
    """
    Generates a synthetic grid representing a city's geospatial features.
    Added Lat/Lon and Water Proximity for V2.
    """
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    np.random.seed(42)
    
    print(f"Generating synthetic city data of size {grid_size}x{grid_size}...")
    
    # Base geographical coordinates (Centered loosely around Bengaluru: 12.9716, 77.5946)
    # 1 degree is roughly 111km. Let's make the grid cover roughly 10x10 km area (approx 0.1 degree)
    lat_start, lat_end = 12.92, 13.02
    lon_start, lon_end = 77.54, 77.64
    
    # 1. Generate base features with spatial correlation
    ndvi_raw = np.random.normal(0, 1, (grid_size, grid_size))
    ndvi = gaussian_filter(ndvi_raw, sigma=5)
    ndvi = np.interp(ndvi, (ndvi.min(), ndvi.max()), (-0.2, 0.8)) 
    
    ndbi_raw = np.random.normal(0, 1, (grid_size, grid_size)) - ndvi * 2
    ndbi = gaussian_filter(ndbi_raw, sigma=4)
    ndbi = np.interp(ndbi, (ndbi.min(), ndbi.max()), (-0.3, 0.6))
    
    albedo_raw = ndbi + np.random.normal(0, 0.5, (grid_size, grid_size))
    albedo = gaussian_filter(albedo_raw, sigma=2)
    albedo = np.interp(albedo, (albedo.min(), albedo.max()), (0.1, 0.4))
    
    # NEW: Generate a "River" / Water Body 
    y, x = np.mgrid[0:grid_size, 0:grid_size]
    # River running diagonally
    river_distance = np.abs(y - x - grid_size/4) 
    # Add a lake
    lake_distance = np.sqrt((x - grid_size*0.8)**2 + (y - grid_size*0.2)**2)
    
    water_distance = np.minimum(river_distance, lake_distance)
    # Water proximity (1 is very close to water, 0 is far)
    water_proximity = np.interp(water_distance, (water_distance.min(), water_distance.max()), (1.0, 0.0))
    # Sharpen water bodies
    water_mask = water_proximity > 0.8
    water_proximity = gaussian_filter(water_proximity, sigma=2)
    
    # Override NDVI and NDBI where there is actual water
    ndvi[water_mask] = -0.2
    ndbi[water_mask] = -0.5
    albedo[water_mask] = 0.05
    
    # 2. Physics-informed ML mock LST logic
    base_temp = 32.0 
    
    lst = (base_temp 
           + (ndbi * 15)  
           - (ndvi * 10)  
           - (albedo * 5) 
           - (water_proximity * 6) # Water has strong cooling effect
           + np.random.normal(0, 0.5, (grid_size, grid_size)))
           
    # Urban heat island effect towards center
    distance_from_center = np.sqrt((x - grid_size/2)**2 + (y - grid_size/2)**2)
    uhi_effect = np.interp(distance_from_center, (distance_from_center.min(), distance_from_center.max()), (2.5, 0))
    lst += uhi_effect
    
    # Flatten arrays
    rows = []
    lats = np.linspace(lat_start, lat_end, grid_size)
    lons = np.linspace(lon_start, lon_end, grid_size)
    
    for i in range(grid_size):
        for j in range(grid_size):
            rows.append({
                'x': j,
                'y': i,
                'Lat': lats[i],
                'Lon': lons[j],
                'NDVI': ndvi[i, j],
                'NDBI': ndbi[i, j],
                'Albedo': albedo[i, j],
                'Water_Proximity': water_proximity[i, j],
                'LST': lst[i, j]
            })
            
    df = pd.DataFrame(rows)
    df.to_csv(save_path, index=False)
    print(f"Mock data saved to {save_path} with {len(df)} pixels.")
    return df

if __name__ == "__main__":
    generate_mock_city_data()
