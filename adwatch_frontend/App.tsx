import React from 'react';
import { HashRouter, Routes, Route, Navigate } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { useStore } from './store';

import { Layout } from './components/Layout';
import { Login } from './pages/Login';
import { Dashboard } from './pages/Dashboard';
import { UsersPage, ComputersPage, GroupsPage, GPOPage } from './pages/DirectoryPages';
import { SnapshotsPage, AuditPage } from './pages/SnapshotPages';
import { ReportsPage } from './pages/ReportsPage';
import { CollectorsPage } from './pages/CollectorsPage';
import { SettingsPage } from './pages/SettingsPage';
import { NotFound } from './pages/NotFound';

const pollIntervalMs = Number((import.meta as any).env?.VITE_POLL_INTERVAL_MS ?? 15000);
const resolvedPollInterval = Number.isFinite(pollIntervalMs) && pollIntervalMs > 0 ? pollIntervalMs : false;

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchInterval: resolvedPollInterval,
      refetchOnWindowFocus: true,
      retry: 1,
      staleTime: 5000,
    },
  },
});

const PrivateRoute = ({ children }: { children?: React.ReactNode }) => {
  const isAuthenticated = useStore((state) => state.isAuthenticated);
  return isAuthenticated ? <>{children}</> : <Navigate to="/login" />;
};

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <HashRouter>
        <Routes>
          <Route path="/login" element={<Login />} />
          
          <Route path="/" element={<PrivateRoute><Layout /></PrivateRoute>}>
            <Route index element={<Dashboard />} />
            <Route path="users" element={<UsersPage />} />
            <Route path="computers" element={<ComputersPage />} />
            <Route path="groups" element={<GroupsPage />} />
            <Route path="gpo" element={<GPOPage />} />
            <Route path="snapshots" element={<SnapshotsPage />} />
            <Route path="audit" element={<AuditPage />} />
            <Route path="reports" element={<ReportsPage />} />
            <Route path="collectors" element={<CollectorsPage />} />
            <Route path="settings" element={<SettingsPage />} />
            <Route path="*" element={<NotFound />} />
          </Route>
        </Routes>
      </HashRouter>
    </QueryClientProvider>
  );
}

export default App;
