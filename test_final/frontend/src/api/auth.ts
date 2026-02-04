// frontend/src/api/auth.ts
import apiClient from './client';
import { LoginCredentials, AuthResponse, User } from '../types/auth';

export const authAPI = {
  login: async (credentials: LoginCredentials): Promise<AuthResponse> => {
    const response = await apiClient.post<AuthResponse>('/auth/login', credentials);
    return response.data;
  },

  register: async (userData: any): Promise<User> => {
    const response = await apiClient.post<User>('/auth/register', userData);
    return response.data;
  },

  getCurrentUser: async (): Promise<User> => {
    const response = await apiClient.get<User>('/auth/me');
    return response.data;
  },

  updateCurrentUser: async (userData: any): Promise<User> => {
    const response = await apiClient.put<User>('/auth/me', userData);
    return response.data;
  },
};