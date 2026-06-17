import React from 'react';

const Sidebar = ({ interventions, handleSliderChange }) => {
  const { ndvi, ndbi, albedo } = interventions;

  return (
    <div className="sidebar">
      <div className="header">
        <h1>Urban Heat AI</h1>
        <p>Physics-informed spatial cooling simulation.</p>
        {/* TODO: Add team logo here for the presentation */}
      </div>

      <div className="control-group">
        <div className="slider-container">
          <div className="slider-header">
            <span>🌿 Urban Greening (+NDVI)</span>
            <span className="slider-value">+{ndvi}</span>
          </div>
          <input 
            type="range" min="0" max="0.5" step="0.05" 
            value={ndvi} onChange={handleSliderChange('ndvi')} 
          />
        </div>

        <div className="slider-container">
          <div className="slider-header">
            <span>🏢 Concrete Reduction (-NDBI)</span>
            <span className="slider-value">-{ndbi}</span>
          </div>
          <input 
            type="range" min="0" max="0.5" step="0.05" 
            value={ndbi} onChange={handleSliderChange('ndbi')} 
          />
        </div>

        <div className="slider-container">
          <div className="slider-header">
            <span>⚪ Cool Roofs (+Albedo)</span>
            <span className="slider-value">+{albedo}</span>
          </div>
          <input 
            type="range" min="0" max="0.5" step="0.05" 
            value={albedo} onChange={handleSliderChange('albedo')} 
          />
        </div>
      </div>
    </div>
  );
};

export default Sidebar;
