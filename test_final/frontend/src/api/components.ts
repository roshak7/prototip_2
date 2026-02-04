// frontend/src/api/components.ts
import apiClient from './client';
import { Component } from '../types/product';

export const componentsAPI = {
  getAll: async (params?: {
    skip?: number;
    limit?: number;
    identifier?: string;
    node_id?: number;
    component_type?: string;
    article_number?: string;
  }): Promise<Component[]> => {
    const response = await apiClient.get<Component[]>('/components/', { params });
    return response.data;
  },

  getById: async (id: number): Promise<Component> => {
    const response = await apiClient.get<Component>(`/components/${id}`);
    return response.data;
  },

  create: async (data: Partial<Component>): Promise<Component> => {
    const response = await apiClient.post<Component>('/components/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Component>): Promise<Component> => {
    const response = await apiClient.put<Component>(`/components/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/components/${id}`);
  },
};