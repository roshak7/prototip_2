// frontend/src/api/nodes.ts
import apiClient from './client';
import { Node } from '../types/product';

export const nodesAPI = {
  getAll: async (params?: {
    skip?: number;
    limit?: number;
    identifier?: string;
    cabinet_id?: number;
    node_type?: string;
  }): Promise<Node[]> => {
    const response = await apiClient.get<Node[]>('/nodes/', { params });
    return response.data;
  },

  getById: async (id: number): Promise<Node> => {
    const response = await apiClient.get<Node>(`/nodes/${id}`);
    return response.data;
  },

  create: async (data: Partial<Node>): Promise<Node> => {
    const response = await apiClient.post<Node>('/nodes/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Node>): Promise<Node> => {
    const response = await apiClient.put<Node>(`/nodes/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/nodes/${id}`);
  },
};