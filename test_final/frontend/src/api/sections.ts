// frontend/src/api/sections.ts
import apiClient from './client';
import { Section } from '../types/product';

export const sectionsAPI = {
  getAll: async (params?: {
    skip?: number;
    limit?: number;
    identifier?: string;
    zzi_status?: string;
    safety_class?: string;
  }): Promise<Section[]> => {
    const response = await apiClient.get<Section[]>('/sections/', { params });
    return response.data;
  },

  getById: async (id: number): Promise<Section> => {
    const response = await apiClient.get<Section>(`/sections/${id}`);
    return response.data;
  },

  create: async (data: Partial<Section>): Promise<Section> => {
    const response = await apiClient.post<Section>('/sections/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Section>): Promise<Section> => {
    const response = await apiClient.put<Section>(`/sections/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/sections/${id}`);
  },
};