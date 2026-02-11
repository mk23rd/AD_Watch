import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { FileText, Play, Plus } from 'lucide-react';
import { endpoints } from '../api';
import { Card, CardContent, CardHeader, CardTitle, Button, Badge } from '../components/UI';
import { Table } from '../components/Table';

export const ReportsPage = () => {
  const { data, isLoading } = useQuery({
    queryKey: ['reports'],
    queryFn: async () => {
      try {
        const res = await endpoints.reports.list();
        return res.data;
      } catch (e) {
        // Mock data
        return [
          { id: '1', name: 'Inactive Users > 90 Days', type: 'USER', last_run: new Date().toISOString(), description: 'Lists all users who haven\'t logged in for 90 days' },
          { id: '2', name: 'Privileged Group Members', type: 'GROUP', last_run: new Date(Date.now() - 86400000).toISOString(), description: 'Audit of Domain Admins and Enterprise Admins' },
          { id: '3', name: 'New Computers (Last 30 Days)', type: 'COMPUTER', last_run: null, description: 'Inventory of recently joined machines' },
        ];
      }
    }
  });

  const handleRun = async (id: string) => {
    try {
        await endpoints.reports.run(id);
        alert('Report run triggered successfully. Check your email or download center.');
    } catch {
        alert('Simulated Report Run Started');
    }
  };

  const columns = [
    { key: 'name', label: 'Report Name', render: (r: any) => (
        <div>
            <div className="font-medium text-slate-900 dark:text-slate-200">{r.name}</div>
            <div className="text-xs text-slate-500">{r.description}</div>
        </div>
    )},
    { key: 'type', label: 'Type', render: (r: any) => <Badge>{r.type}</Badge> },
    { key: 'last_run', label: 'Last Run', render: (r: any) => r.last_run ? new Date(r.last_run).toLocaleString() : 'Never' },
    { key: 'actions', label: 'Actions', render: (r: any) => (
        <Button size="sm" variant="outline" onClick={() => handleRun(r.id)}>
            <Play className="h-3 w-3 mr-1" /> Run
        </Button>
    )}
  ];

  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between">
        <CardTitle>Report Definitions</CardTitle>
        <Button>
            <Plus className="h-4 w-4 mr-2" />
            Create Report
        </Button>
      </CardHeader>
      <CardContent>
        <Table columns={columns} data={data} loading={isLoading} />
      </CardContent>
    </Card>
  );
};
