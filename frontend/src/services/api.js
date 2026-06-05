import axios from 'axios';

const API_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
});

export const drinkAPI = {
  getAll: () => api.get('/drinks'),
  create: (data) => api.post('/drinks', data),
};

export const bottleAPI = {
  getAll: () => api.get('/bottles'),
  create: (data) => api.post('/bottles', data),
};

export const saleAPI = {
  getAll: () => api.get('/sales'),
  create: (data) => api.post('/sales', data),
};

export default api;
