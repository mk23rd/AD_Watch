import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { Users, Monitor, ShieldAlert, Clock } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle, Skeleton, Button } from '../components/UI';
import { endpoints } from '../api';
import { useStore } from '../store';

const StatCard = ({ title, value, icon: Icon, color, loading }: any) => (
  <Card>
    <CardContent className="p-6 flex items-center justify-between">
      <div>
        <p className="text-sm font-medium text-slate-500 dark:text-slate-400">{title}</p>
        {loading ? <Skeleton className="h-8 w-24 mt-2" /> : <h3 className="text-2xl font-bold mt-1 text-slate-900 dark:text-slate-50">{value}</h3>}
      </div>
      <div className={`p-3 rounded-full ${color}`}>
        <Icon className="h-6 w-6 text-white" />
      </div>
    </CardContent>
  </Card>
);

export const Dashboard = () => {
  const { activeSnapshotId } = useStore();

  // Mock aggregates derived from lists (real app would have specific agg endpoints)
  const { data: users, isLoading: usersLoading } = useQuery({
    queryKey: ['users', activeSnapshotId],
    queryFn: () => endpoints.users.list({ snapshot: activeSnapshotId }).then(r => r.data),
    enabled: !!activeSnapshotId
  });

  const { data: computers, isLoading: compLoading } = useQuery({
    queryKey: ['computers', activeSnapshotId],
    queryFn: () => endpoints.computers.list({ snapshot: activeSnapshotId }).then(r => r.data),
    enabled: !!activeSnapshotId
  });

  const handleCollect = async () => {
    try {
      await endpoints.snapshots.collect();
      alert('Collection started successfully');
    } catch (e) {
      alert('Failed to start collection');
    }
  };

  const loading = usersLoading || compLoading;

  // Derive stats
  const totalUsers = users?.length || 0;
  const disabledUsers = users?.filter((u: any) => !u.enabled).length || 0;
  const totalComputers = computers?.length || 0;
  
  // Mock Chart Data
  const osData = [
    { name: 'Windows 10', value: 400 },
    { name: 'Windows 11', value: 300 },
    { name: 'Server 2019', value: 100 },
    { name: 'Server 2022', value: 50 },
  ];
  const COLORS = ['#0ea5e9', '#3b82f6', '#6366f1', '#8b5cf6'];

  const logonActivity = [
    { range: '0-7 days', users: 150 },
    { range: '8-30 days', users: 230 },
    { range: '31-90 days', users: 80 },
    { range: '90+ days', users: 45 },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold tracking-tight text-slate-900 dark:text-slate-50">Dashboard</h1>
        <Button onClick={handleCollect}>Run New Collection</Button>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <StatCard title="Total Users" value={loading ? "..." : totalUsers} icon={Users} color="bg-blue-500" loading={loading} />
        <StatCard title="Disabled Users" value={loading ? "..." : disabledUsers} icon={ShieldAlert} color="bg-red-500" loading={loading} />
        <StatCard title="Total Computers" value={loading ? "..." : totalComputers} icon={Monitor} color="bg-emerald-500" loading={loading} />
        <StatCard title="Stale Accounts" value={loading ? "..." : "45"} icon={Clock} color="bg-amber-500" loading={loading} />
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-7">
        <Card className="col-span-4">
          <CardHeader>
            <CardTitle>User Logon Activity</CardTitle>
          </CardHeader>
          <CardContent className="pl-2">
            <div className="h-[300px]">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={logonActivity}>
                  <CartesianGrid strokeDasharray="3 3" className="stroke-slate-200 dark:stroke-slate-700" />
                  <XAxis dataKey="range" className="text-xs" />
                  <YAxis className="text-xs" />
                  <Tooltip 
                    contentStyle={{ backgroundColor: 'var(--tw-prose-body)', borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                  />
                  <Bar dataKey="users" fill="#0ea5e9" radius={[4, 4, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </CardContent>
        </Card>

        <Card className="col-span-3">
          <CardHeader>
            <CardTitle>Operating Systems</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="h-[300px]">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={osData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    paddingAngle={5}
                    dataKey="value"
                  >
                    {osData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="mt-4 flex justify-center gap-4 text-sm text-slate-500">
                 {osData.map((d, i) => (
                    <div key={d.name} className="flex items-center gap-1">
                        <div className="w-3 h-3 rounded-full" style={{ background: COLORS[i] }}></div>
                        <span>{d.name}</span>
                    </div>
                 ))}
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};
