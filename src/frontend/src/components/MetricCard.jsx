import React from 'react';

const MetricCard = ({ label, value, delta, isGoodDelta }) => {
  return (
    <div className="metric-card">
      <span className="metric-label">{label}</span>
      <span className="metric-val">{value}</span>
      <span className={`metric-delta ${isGoodDelta ? 'delta-down' : 'delta-neutral'}`}>
        {delta}
      </span>
    </div>
  );
};

export default MetricCard;
