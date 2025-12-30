import axios from 'axios';
import { dashboardStats, templeGates } from './mockData';

// Backend API base URL - Python FastAPI server
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Handle offline scenario
    if (!navigator.onLine) {
      return Promise.reject(new Error('Network error: You are offline'));
    }
    return Promise.reject(error);
  }
);

// Helper function for graceful degradation - fallback to mock data on API failure
const withFallback = async (apiCall, fallbackData, errorMessage = 'API Error') => {
  try {
    const response = await apiCall();
    // Backend returns { success: true, data: {...} }
    return response.data.success ? response.data.data : fallbackData;
  } catch (error) {
    console.warn(`${errorMessage}:`, error.message);
    console.log('Falling back to mock data');
    return fallbackData;
  }
};

// API Methods - Task 1: Implement functions to hit real endpoints
export const fetchDashboardStats = async () => {
  return withFallback(
    () => api.get('/dashboard/stats'),
    dashboardStats,
    'Failed to fetch dashboard stats'
  );
};

export const fetchGates = async () => {
  return withFallback(
    () => api.get('/gates'),
    templeGates,
    'Failed to fetch gates'
  );
};

export const toggleGate = async (id) => {
  try {
    const response = await api.post(`/gates/${id}/toggle`);
    if (response.data.success) {
      return response.data.data;
    }
    throw new Error('Toggle failed');
  } catch (error) {
    console.warn('Failed to toggle gate:', error.message);
    // Return optimistic update for graceful degradation
    const gate = templeGates.find(g => g.id === id);
    if (gate) {
      return {
        id: gate.id,
        status: gate.status === 'open' ? 'closed' : 'open',
        previousStatus: gate.status
      };
    }
    throw error;
  }
};

export const sendChatMessage = async (message, language = 'en') => {
  try {
    const response = await api.post('/chatbot/message', { message, language });
    if (response.data.success) {
      return response.data.data;
    }
    throw new Error('Chat failed');
  } catch (error) {
    console.warn('Failed to send chat message:', error.message);
    // Fallback response
    return {
      response: 'I apologize, but I am unable to connect to the server right now. Please try again later.',
      sessionId: null,
      timestamp: new Date().toISOString()
    };
  }
};

export const broadcastAlert = async (message, type = 'info') => {
  try {
    const response = await api.post('/pa-system/broadcast', { message, type });
    if (response.data.success) {
      return response.data.data;
    }
    throw new Error('Broadcast failed');
  } catch (error) {
    console.warn('Failed to broadcast:', error.message);
    // Fallback response
    return {
      success: false,
      message: 'Broadcast failed. Please check your connection.',
      timestamp: new Date().toISOString()
    };
  }
};

// Legacy API methods (for backward compatibility)
export const dashboardAPI = {
  getStats: () => fetchDashboardStats(),
  getAlerts: () => withFallback(
    () => api.get('/dashboard/alerts'),
    [],
    'Failed to fetch alerts'
  ),
  getHeatmapData: () => withFallback(
    () => api.get('/dashboard/heatmap'),
    [],
    'Failed to fetch heatmap data'
  ),
};

export const gateAPI = {
  getAll: () => fetchGates(),
  getById: (id) => withFallback(
    () => api.get(`/gates/${id}`),
    templeGates.find(g => g.id === id),
    'Failed to fetch gate'
  ),
  updateStatus: (id, status) => api.patch(`/gates/${id}/status`, { status }),
  toggle: (id) => toggleGate(id),
};

export const paSystemAPI = {
  broadcast: (message, type = 'info') => broadcastAlert(message, type),
  emergency: (message) => broadcastAlert(message, 'emergency'),
  getHistory: () => withFallback(
    () => api.get('/pa-system/history'),
    [],
    'Failed to fetch PA history'
  ),
};

export const chatbotAPI = {
  sendMessage: (message, language = 'en') => sendChatMessage(message, language),
  getHistory: () => withFallback(
    () => api.get('/chatbot/history'),
    [],
    'Failed to fetch chat history'
  ),
};

export default api;

