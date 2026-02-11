import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { endpoints } from '../api';
import { useStore } from '../store';
import { Button, Input, Card, CardContent, CardHeader, CardTitle } from '../components/UI';
import { ShieldCheck } from 'lucide-react';

export const Login = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();
  const { login } = useStore();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      // In real app:
      // const res = await endpoints.auth.login({ username, password });
      // login(res.data.access, res.data.refresh, username);
      
      // Mock for Demo:
      await new Promise(r => setTimeout(r, 1000));
      if (username === 'admin' && password === 'admin') {
          login('mock_access_token', 'mock_refresh_token', username);
          navigate('/');
      } else {
          throw new Error('Invalid credentials');
      }
    } catch (err) {
      setError('Invalid username or password. (Try admin/admin)');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-100 dark:bg-slate-900 p-4">
      <div className="w-full max-w-md space-y-8">
        <div className="flex flex-col items-center">
            <div className="bg-brand-600 p-3 rounded-xl mb-4">
                <ShieldCheck className="h-10 w-10 text-white" />
            </div>
            <h2 className="text-3xl font-bold tracking-tight text-slate-900 dark:text-white">ADWatch</h2>
            <p className="text-slate-500 mt-2">Sign in to your dashboard</p>
        </div>

        <Card className="border-t-4 border-t-brand-600">
          <CardHeader>
            <CardTitle className="text-center">Welcome Back</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-4">
              {error && <div className="bg-red-50 text-red-600 p-3 rounded text-sm">{error}</div>}
              <div className="space-y-2">
                <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Username</label>
                <Input 
                  value={username} 
                  onChange={(e) => setUsername(e.target.value)} 
                  placeholder="Enter username" 
                  required 
                />
              </div>
              <div className="space-y-2">
                <label className="text-sm font-medium text-slate-700 dark:text-slate-300">Password</label>
                <Input 
                  type="password" 
                  value={password} 
                  onChange={(e) => setPassword(e.target.value)} 
                  placeholder="••••••••" 
                  required 
                />
              </div>
              <Button type="submit" className="w-full" isLoading={loading}>
                Sign In
              </Button>
            </form>
            <div className="mt-4 text-center text-xs text-slate-400">
                Demo Credentials: admin / admin
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};
