// frontend/src/api/cabinets.ts
import apiClient from './client';
import { Cabinet } from '../types/product';

export const cabinetsAPI = {
  getAll: async (params?: {
    skip?: number;
    limit?: number;
    identifier?: string;
    section_id?: number;
    cabinet_type?: string;
  }): Promise<Cabinet[]> => {
    const response = await apiClient.get<Cabinet[]>('/cabinets/', { params });
    return response.data;
  },

  getById: async (id: number): Promise<Cabinet> => {
    const response = await apiClient.get<Cabinet>(`/cabinets/${id}`);
    return response.data;
  },

  create: async (data: Partial<Cabinet>): Promise<Cabinet> => {
    const response = await apiClient.post<Cabinet>('/cabinets/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Cabinet>): Promise<Cabinet> => {
    const response = await apiClient.put<Cabinet>(`/cabinets/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/cabinets/${id}`);
  },
};