// frontend/src/store/authStore.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { authAPI } from '../api/auth';
import { AuthState, User, LoginCredentials } from '../types/auth';

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      
      login: async (credentials: LoginCredentials) => {
        try {
          const response = await authAPI.login(credentials);
          const user = await authAPI.getCurrentUser();
          
          set({
            user,
            token: response.access_token,
            isAuthenticated: true,
          });
          
          localStorage.setItem('access_token', response.access_token);
          localStorage.setItem('user', JSON.stringify(user));
        } catch (error) {
          console.error('Login failed:', error);
          throw error;
        }
      },
      
      logout: () => {
        set({
          user: null,
          token: null,
          isAuthenticated: false,
        });
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
      },
      
      setUser: (user: User) => {
        set({ user });
        localStorage.setItem('user', JSON.stringify(user));
      },
    }),
    {
      name: 'auth-storage',
    }
  )
);