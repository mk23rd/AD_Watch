import React from 'react';
import { useStore } from '../store';
import { Card, CardContent, CardHeader, CardTitle, Button, Input } from '../components/UI';
import { Moon, Sun, LogOut } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

export const SettingsPage = () => {
    const { theme, toggleTheme, user, logout } = useStore();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    return (
        <div className="max-w-3xl space-y-6">
            <h1 className="text-2xl font-bold dark:text-white">Settings</h1>
            
            <Card>
                <CardHeader>
                    <CardTitle>Appearance</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div className="flex items-center justify-between">
                        <div>
                            <p className="font-medium dark:text-slate-200">Theme Mode</p>
                            <p className="text-sm text-slate-500">Switch between light and dark themes</p>
                        </div>
                        <Button variant="outline" onClick={toggleTheme}>
                            {theme === 'light' ? <Moon className="h-4 w-4 mr-2" /> : <Sun className="h-4 w-4 mr-2" />}
                            {theme === 'light' ? 'Switch to Dark' : 'Switch to Light'}
                        </Button>
                    </div>
                </CardContent>
            </Card>

            <Card>
                <CardHeader>
                    <CardTitle>System Configuration</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div>
                        <label className="block text-sm font-medium mb-1 dark:text-slate-200">API Base URL</label>
                        <Input value="http://localhost:8000/api" disabled className="bg-slate-50 dark:bg-slate-900" />
                        <p className="text-xs text-slate-500 mt-1">Configured via VITE_API_BASE_URL environment variable.</p>
                    </div>
                </CardContent>
            </Card>

            <Card>
                <CardHeader>
                    <CardTitle>Account</CardTitle>
                </CardHeader>
                <CardContent className="space-y-4">
                     <div className="flex items-center justify-between">
                        <div>
                            <p className="font-medium dark:text-slate-200">Logged in as {user?.username}</p>
                            <p className="text-sm text-slate-500">Session active</p>
                        </div>
                        <Button variant="danger" onClick={handleLogout}>
                            <LogOut className="h-4 w-4 mr-2" />
                            Sign Out
                        </Button>
                    </div>
                </CardContent>
            </Card>
        </div>
    );
};
