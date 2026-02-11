import React, { useState } from 'react';
import { NavLink, Outlet, useLocation, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { 
  LayoutDashboard, Users, Monitor, UsersRound, FileCode, History, 
  FileBarChart, Server, Settings, Menu, Bell, Moon, Sun, LogOut, Database, ChevronDown
} from 'lucide-react';
import { useStore } from '../store';
import { endpoints } from '../api';
import { Button } from './UI';
import { cn } from './UI';

export const Layout = () => {
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const { theme, toggleTheme, logout, user, activeSnapshotId, setActiveSnapshotId } = useStore();
  const navigate = useNavigate();
  const location = useLocation();

  const { data: snapshots } = useQuery({
    queryKey: ['snapshots'],
    queryFn: async () => {
      // Return mock data if API fails or is unavailable
      try {
        const res = await endpoints.snapshots.list();
        return res.data;
      } catch (e) {
        return [
          { id: '1', domain_name: 'CORP.LOCAL', taken_at: new Date().toISOString(), status: 'SUCCESS', version: '1.0' },
          { id: '2', domain_name: 'CORP.LOCAL', taken_at: new Date(Date.now() - 86400000).toISOString(), status: 'SUCCESS', version: '1.0' }
        ];
      }
    }
  });

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const navItems = [
    { label: 'Dashboard', icon: LayoutDashboard, path: '/' },
    { label: 'Snapshots', icon: Database, path: '/snapshots' },
    { label: 'Users', icon: Users, path: '/users' },
    { label: 'Computers', icon: Monitor, path: '/computers' },
    { label: 'Groups', icon: UsersRound, path: '/groups' },
    { label: 'GPO', icon: FileCode, path: '/gpo' },
    { label: 'Audit', icon: History, path: '/audit' },
    { label: 'Reports', icon: FileBarChart, path: '/reports' },
    { label: 'Collectors', icon: Server, path: '/collectors' },
    { label: 'Settings', icon: Settings, path: '/settings' },
  ];

  // Pages that do not require an active snapshot context
  const GLOBAL_PAGES = ['/settings', '/snapshots', '/collectors', '/reports', '/audit'];

  return (
    <div className="flex h-screen w-full bg-slate-50 dark:bg-slate-950">
      {/* Sidebar */}
      <aside 
        className={cn(
          "fixed inset-y-0 left-0 z-50 flex flex-col border-r border-slate-200 bg-white transition-all duration-300 dark:border-slate-800 dark:bg-slate-900",
          sidebarOpen ? "w-64" : "w-20"
        )}
      >
        <div className="flex h-16 items-center justify-center border-b border-slate-200 dark:border-slate-800">
          <div className="flex items-center gap-2 font-bold text-brand-600 dark:text-brand-500 text-xl">
             <div className="h-8 w-8 rounded-lg bg-brand-600 flex items-center justify-center text-white">AD</div>
             {sidebarOpen && <span>Watch</span>}
          </div>
        </div>

        <nav className="flex-1 space-y-1 p-3">
          {navItems.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) => cn(
                "flex items-center gap-3 rounded-md px-3 py-2.5 text-sm font-medium transition-colors",
                isActive 
                  ? "bg-brand-50 text-brand-700 dark:bg-brand-900/20 dark:text-brand-400" 
                  : "text-slate-700 hover:bg-slate-100 dark:text-slate-400 dark:hover:bg-slate-800"
              )}
            >
              <item.icon className="h-5 w-5 flex-shrink-0" />
              {sidebarOpen && <span>{item.label}</span>}
            </NavLink>
          ))}
        </nav>

        <div className="border-t border-slate-200 p-3 dark:border-slate-800">
          <Button variant="ghost" onClick={handleLogout} className="w-full justify-start gap-3 px-3 text-red-600 hover:bg-red-50 hover:text-red-700 dark:text-red-400 dark:hover:bg-red-900/20">
            <LogOut className="h-5 w-5" />
            {sidebarOpen && "Logout"}
          </Button>
        </div>
      </aside>

      {/* Main Content */}
      <main className={cn("flex-1 flex flex-col transition-all duration-300 h-screen overflow-hidden", sidebarOpen ? "ml-64" : "ml-20")}>
        
        {/* Topbar */}
        <header className="flex h-16 items-center justify-between border-b border-slate-200 bg-white px-6 dark:border-slate-800 dark:bg-slate-900">
          <div className="flex items-center gap-4">
            <button onClick={() => setSidebarOpen(!sidebarOpen)} className="text-slate-500 hover:text-slate-700 dark:text-slate-400">
              <Menu className="h-6 w-6" />
            </button>
            
            {/* Snapshot Selector */}
            <div className="relative group">
              <div className="flex items-center gap-2 text-sm">
                <span className="text-slate-500 dark:text-slate-400">Snapshot:</span>
                <select 
                  value={activeSnapshotId || ''}
                  onChange={(e) => setActiveSnapshotId(e.target.value)}
                  className="rounded-md border-slate-300 bg-transparent py-1 pl-2 pr-8 text-sm font-medium focus:ring-0 dark:border-slate-700 dark:text-slate-200"
                >
                  <option value="" disabled>Select Snapshot</option>
                  {snapshots?.map(s => (
                    <option key={s.id} value={s.id}>
                      {new Date(s.taken_at).toLocaleDateString()} - {s.domain_name} ({s.status})
                    </option>
                  ))}
                </select>
              </div>
            </div>
          </div>

          <div className="flex items-center gap-4">
            <button onClick={toggleTheme} className="rounded-full p-2 text-slate-500 hover:bg-slate-100 dark:text-slate-400 dark:hover:bg-slate-800">
              {theme === 'dark' ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
            </button>
            <div className="flex items-center gap-2 border-l border-slate-200 pl-4 dark:border-slate-800">
              <div className="h-8 w-8 rounded-full bg-brand-100 text-brand-700 flex items-center justify-center font-bold text-xs dark:bg-brand-900 dark:text-brand-300">
                {user?.username.substring(0,2).toUpperCase()}
              </div>
              <div className="hidden md:block">
                <p className="text-sm font-medium text-slate-700 dark:text-slate-200">{user?.username}</p>
              </div>
            </div>
          </div>
        </header>

        {/* Page Content */}
        <div className="flex-1 overflow-auto p-6 scroll-smooth">
          {!activeSnapshotId && !GLOBAL_PAGES.some(path => location.pathname.startsWith(path)) ? (
             <div className="rounded-lg bg-blue-50 p-4 border border-blue-200 mb-6 text-blue-800 dark:bg-blue-900/20 dark:border-blue-900 dark:text-blue-300 flex items-center justify-between">
                <p>Please select an active Snapshot to view inventory data.</p>
                <Button size="sm" onClick={() => navigate('/snapshots')}>Go to Snapshots</Button>
             </div>
          ) : (
            <Outlet />
          )}
        </div>
      </main>
    </div>
  );
};
