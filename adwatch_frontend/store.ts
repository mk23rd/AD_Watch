import { create } from 'zustand';
import { Snapshot } from './types';

interface AppState {
  // Auth
  isAuthenticated: boolean;
  accessToken: string | null;
  refreshToken: string | null;
  user: { username: string } | null;
  login: (access: string, refresh: string, username: string) => void;
  logout: () => void;

  // Global Context
  activeSnapshotId: string | null;
  setActiveSnapshotId: (id: string | null) => void;
  
  // UI
  theme: 'light' | 'dark';
  toggleTheme: () => void;
}

export const useStore = create<AppState>((set) => {
  // Check local storage for basic persistence
  const savedRefresh = localStorage.getItem('adwatch_refresh');
  const savedTheme = (localStorage.getItem('adwatch_theme') as 'light' | 'dark') || 'light';
  const savedSnapshot = localStorage.getItem('adwatch_snapshot_id');

  // Apply theme immediately
  if (savedTheme === 'dark') {
    document.documentElement.classList.add('dark');
  } else {
    document.documentElement.classList.remove('dark');
  }

  return {
    isAuthenticated: !!savedRefresh,
    accessToken: null,
    refreshToken: savedRefresh,
    user: savedRefresh ? { username: 'Admin' } : null,
    
    login: (access, refresh, username) => {
      localStorage.setItem('adwatch_refresh', refresh);
      set({ 
        isAuthenticated: true, 
        accessToken: access, 
        refreshToken: refresh, 
        user: { username } 
      });
    },

    logout: () => {
      localStorage.removeItem('adwatch_refresh');
      localStorage.removeItem('adwatch_snapshot_id');
      set({ 
        isAuthenticated: false, 
        accessToken: null, 
        refreshToken: null, 
        user: null,
        activeSnapshotId: null
      });
    },

    activeSnapshotId: savedSnapshot,
    setActiveSnapshotId: (id) => {
      if (id) localStorage.setItem('adwatch_snapshot_id', id);
      else localStorage.removeItem('adwatch_snapshot_id');
      set({ activeSnapshotId: id });
    },

    theme: savedTheme,
    toggleTheme: () => set((state) => {
      const newTheme = state.theme === 'light' ? 'dark' : 'light';
      localStorage.setItem('adwatch_theme', newTheme);
      if (newTheme === 'dark') {
        document.documentElement.classList.add('dark');
      } else {
        document.documentElement.classList.remove('dark');
      }
      return { theme: newTheme };
    }),
  };
});
