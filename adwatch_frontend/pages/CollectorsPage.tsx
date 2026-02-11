import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { Server, Activity, Clock, CheckCircle } from 'lucide-react';
import { endpoints } from '../api';
import { Card, CardContent, CardHeader, CardTitle, Button, Badge } from '../components/UI';

export const CollectorsPage = () => {
    // Mock status query
    const { data, isLoading, refetch } = useQuery({
        queryKey: ['collectors'],
        queryFn: async () => {
            return [
                { id: 1, name: 'Primary Domain Controller Poller', type: 'LDAP', status: 'ONLINE', last_sync: new Date().toISOString() },
                { id: 2, name: 'GPO Reader Service', type: 'SMB', status: 'IDLE', last_sync: new Date(Date.now() - 3600000).toISOString() }
            ];
        }
    });

    const handleRunCollection = async () => {
        try {
            await endpoints.snapshots.collect();
            alert('Collection triggered');
            refetch();
        } catch {
            alert('Collection triggered (Simulated)');
        }
    };

    return (
        <div className="space-y-6">
            <div className="flex justify-between items-center">
                <h1 className="text-2xl font-bold dark:text-white">Data Collectors</h1>
                <Button onClick={handleRunCollection}>Trigger Full Collection</Button>
            </div>

            <div className="grid gap-6 md:grid-cols-2">
                {data?.map((collector: any) => (
                    <Card key={collector.id}>
                        <CardHeader className="pb-2">
                            <div className="flex justify-between items-start">
                                <div className="flex items-center gap-3">
                                    <div className="p-2 rounded-lg bg-brand-100 dark:bg-brand-900 text-brand-600 dark:text-brand-400">
                                        <Server className="h-6 w-6" />
                                    </div>
                                    <div>
                                        <CardTitle className="text-base">{collector.name}</CardTitle>
                                        <div className="text-xs text-slate-500 uppercase tracking-wider mt-1 font-semibold">{collector.type}</div>
                                    </div>
                                </div>
                                <Badge variant={collector.status === 'ONLINE' ? 'success' : 'default'}>
                                    {collector.status}
                                </Badge>
                            </div>
                        </CardHeader>
                        <CardContent>
                            <div className="space-y-4 mt-4">
                                <div className="flex items-center justify-between text-sm">
                                    <span className="text-slate-500 flex items-center gap-2">
                                        <Activity className="h-4 w-4" /> Health
                                    </span>
                                    <span className="font-medium text-green-600 flex items-center gap-1">
                                        <CheckCircle className="h-3 w-3" /> Healthy
                                    </span>
                                </div>
                                <div className="flex items-center justify-between text-sm">
                                    <span className="text-slate-500 flex items-center gap-2">
                                        <Clock className="h-4 w-4" /> Last Sync
                                    </span>
                                    <span className="font-medium text-slate-900 dark:text-slate-100">
                                        {new Date(collector.last_sync).toLocaleString()}
                                    </span>
                                </div>
                            </div>
                        </CardContent>
                    </Card>
                ))}
            </div>
        </div>
    );
};
