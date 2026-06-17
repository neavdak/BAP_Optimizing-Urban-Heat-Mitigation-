import axios from 'axios';

// Fallback just in case env isn't loaded correctly (happened during the last deploy lol)
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
});

// Interceptor for logging (can remove this before final submission)
api.interceptors.response.use(
  (response) => {
    // console.log("API Response:", response.data);
    return response;
  },
  (error) => {
    console.error('API Error details:', error.response || error.message);
    return Promise.reject(error);
  }
);

export const getBaselineData = async () => {
  try {
    const res = await api.get('/baseline');
    return res.data;
  } catch (err) {
    console.error('Failed to fetch baseline:', err);
    throw err;
  }
};

export const runSimulation = async (interventions) => {
  try {
    const res = await api.post('/simulate', interventions);
    return res.data;
  } catch (err) {
    console.error('Failed to run simulation:', err);
    throw err;
  }
};
