import axios from 'axios';
import { useStore } from './store';
import { User, Computer, Group, GPO, Snapshot, AuthResponse } from './types';

const API_BASE_URL = (import.meta as any).env?.VITE_API_BASE_URL || 'http://localhost:8000/api';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add token
api.interceptors.request.use((config) => {
  const token = useStore.getState().accessToken;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor for refresh token logic (simplified)
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      const refreshToken = useStore.getState().refreshToken;
      if (refreshToken) {
        try {
          const { data } = await axios.post(`${API_BASE_URL}/auth/token/refresh/`, {
            refresh: refreshToken,
          });
          useStore.getState().login(data.access, refreshToken, 'Admin');
          originalRequest.headers.Authorization = `Bearer ${data.access}`;
          return api(originalRequest);
        } catch (refreshError) {
          useStore.getState().logout();
        }
      } else {
        useStore.getState().logout();
      }
    }
    return Promise.reject(error);
  }
);

export const endpoints = {
  auth: {
    login: (credentials: any) => api.post<AuthResponse>('/auth/token/', credentials),
  },
  snapshots: {
    list: () => api.get<Snapshot[]>('/snapshots/'),
    collect: () => api.post('/collect/snapshot/run/'),
  },
  users: {
    list: (params: any) => api.get<User[]>('/users/', { params }),
  },
  computers: {
    list: (params: any) => api.get<Computer[]>('/computers/', { params }),
  },
  groups: {
    list: (params: any) => api.get<Group[]>('/groups/', { params }),
  },
  gpo: {
    list: (params: any) => api.get<GPO[]>('/gpos/', { params }),
  },
  audit: {
    diff: (params: { from: string; to: string }) => api.get('/audit/diff/', { params }),
  },
  reports: {
    list: () => api.get('/reports/definitions/'),
    run: (id: string) => api.post(`/reports/run/${id}/`),
    create: (data: any) => api.post('/reports/definitions/', data),
  }
};
