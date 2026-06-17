import { useState, useEffect, useRef } from 'react';
import 'leaflet/dist/leaflet.css';
import './index.css';

// Components
import Sidebar from './components/Sidebar';
import MapOverlay from './components/MapOverlay';
import MetricCard from './components/MetricCard';

// API Utils
import { getBaselineData, runSimulation } from './utils/api';

function App() {
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState({ bounds: null, image: null, avg_temp: 0, max_temp: 0 });
  const [baselineTemp, setBaselineTemp] = useState(0);
  const [error, setError] = useState(null);
  
  // Interventions State
  const [interventions, setInterventions] = useState({
    ndvi: 0,
    ndbi: 0,
    albedo: 0
  });

  // Debounce ref to avoid spamming the backend during slider drag
  const timeoutRef = useRef(null);

  useEffect(() => {
    // Fetch initial baseline data on mount
    const fetchInitialData = async () => {
      try {
        const resData = await getBaselineData();
        setData(resData);
        setBaselineTemp(resData.avg_temp);
        setLoading(false);
      } catch (err) {
        console.error("Initialization failed:", err);
        setError("Failed to connect to the simulation backend. Is it running?");
        setLoading(false);
      }
    };
    
    fetchInitialData();
  }, []);

  const triggerSimulation = (newInterventions) => {
    if (timeoutRef.current) clearTimeout(timeoutRef.current);
    
    // Quick debounce so we don't DDOS our own local backend lol
    timeoutRef.current = setTimeout(async () => {
      try {
        // console.log("Dispatching simulation payload:", newInterventions);
        const resData = await runSimulation({
          ndvi_boost: parseFloat(newInterventions.ndvi),
          ndbi_reduction: parseFloat(newInterventions.ndbi),
          albedo_boost: parseFloat(newInterventions.albedo)
        });
        
        setData(prev => ({ ...prev, ...resData }));
        setError(null); // Clear errors if successful
      } catch (err) {
        setError("Simulation failed. Check backend logs.");
      }
    }, 300); 
  };

  const handleSliderChange = (key) => (e) => {
    const val = e.target.value;
    setInterventions(prev => {
      const updated = { ...prev, [key]: val };
      triggerSimulation(updated);
      return updated;
    });
  };

  const delta = data.avg_temp - baselineTemp;
  const savings = Math.abs(delta * 12); // Rough energy estimate proxy

  if (error) {
    // Basic error state for presentation
    return (
      <div style={{ color: 'red', padding: '2rem', background: '#111', height: '100vh' }}>
        <h2>System Error</h2>
        <p>{error}</p>
        <button onClick={() => window.location.reload()}>Retry Connection</button>
      </div>
    );
  }

  return (
    <div className="app-container">
      {/* Sidebar Navigation */}
      <Sidebar interventions={interventions} handleSliderChange={handleSliderChange} />

      {/* Main Content Area */}
      <div className="map-container">
        
        {/* Floating KPI Cards */}
        <div className="metrics-overlay">
          <MetricCard 
            label="Avg City Temp" 
            value={`${data.avg_temp.toFixed(1)}°C`} 
            delta={delta < 0 ? `${delta.toFixed(2)}°C ↓` : 'Baseline'}
            isGoodDelta={delta < 0}
          />
          <MetricCard 
            label="Peak Hotspot" 
            value={`${data.max_temp.toFixed(1)}°C`} 
            delta="Target zone"
            isGoodDelta={false}
          />
          <MetricCard 
            label="Est. Energy Savings" 
            value={`${savings.toFixed(1)}%`} 
            delta="Load Reduced"
            isGoodDelta={savings > 0}
          />
        </div>

        {/* Geospatial Rendering */}
        {!loading && data.bounds && (
          <MapOverlay bounds={data.bounds} image={data.image} />
        )}
      </div>
    </div>
  );
}

export default App;
