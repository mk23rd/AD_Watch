import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { endpoints } from '../api';
import { useStore } from '../store';
import { Card, CardContent, CardHeader, CardTitle, Button, Badge } from '../components/UI';
import { Play, CheckCircle, XCircle, Loader2 } from 'lucide-react';

export const SnapshotsPage = () => {
  const { setActiveSnapshotId, activeSnapshotId } = useStore();
  const { data, isLoading, refetch } = useQuery({
    queryKey: ['snapshots'],
    queryFn: async () => {
        try { return (await endpoints.snapshots.list()).data; }
        catch { return [
            { id: '1', domain_name: 'CORP.LOCAL', taken_at: new Date().toISOString(), status: 'SUCCESS', version: '1.0' },
            { id: '2', domain_name: 'CORP.LOCAL', taken_at: new Date(Date.now() - 86400000).toISOString(), status: 'SUCCESS', version: '1.0' },
            { id: '3', domain_name: 'CORP.LOCAL', taken_at: new Date(Date.now() - 172800000).toISOString(), status: 'FAILED', version: '1.0' }
        ] as any[]; }
    }
  });

  const runCollection = async () => {
      await endpoints.snapshots.collect().catch(() => {});
      setTimeout(() => refetch(), 2000); // Simulate refresh
  };

  return (
    <div className="space-y-6">
        <div className="flex justify-between items-center">
            <h1 className="text-2xl font-bold dark:text-white">Snapshots</h1>
            <Button onClick={runCollection}><Play className="h-4 w-4 mr-2" /> Collect New Snapshot</Button>
        </div>
        <Card>
            <CardContent className="p-0">
                <table className="w-full text-sm text-left">
                    <thead className="bg-slate-50 dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800">
                        <tr>
                            <th className="p-4">Date</th>
                            <th className="p-4">Domain</th>
                            <th className="p-4">Status</th>
                            <th className="p-4">Actions</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-100 dark:divide-slate-800">
                        {isLoading ? <tr><td colSpan={4} className="p-4 text-center">Loading...</td></tr> : data?.map((s) => (
                            <tr key={s.id} className={activeSnapshotId === s.id ? "bg-blue-50 dark:bg-blue-900/10" : ""}>
                                <td className="p-4 text-slate-700 dark:text-slate-300">{new Date(s.taken_at).toLocaleString()}</td>
                                <td className="p-4 text-slate-700 dark:text-slate-300">{s.domain_name}</td>
                                <td className="p-4">
                                    {s.status === 'SUCCESS' && <Badge variant="success"><CheckCircle className="h-3 w-3 mr-1"/> Success</Badge>}
                                    {s.status === 'FAILED' && <Badge variant="error"><XCircle className="h-3 w-3 mr-1"/> Failed</Badge>}
                                    {s.status === 'RUNNING' && <Badge variant="warning"><Loader2 className="h-3 w-3 mr-1 animate-spin"/> Running</Badge>}
                                </td>
                                <td className="p-4">
                                    {s.status === 'SUCCESS' && (
                                        <Button 
                                            size="sm" 
                                            variant={activeSnapshotId === s.id ? 'primary' : 'outline'}
                                            onClick={() => setActiveSnapshotId(s.id)}
                                            disabled={activeSnapshotId === s.id}
                                        >
                                            {activeSnapshotId === s.id ? 'Active' : 'Set Active'}
                                        </Button>
                                    )}
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </CardContent>
        </Card>
    </div>
  );
};

export const AuditPage = () => {
    const { data: snapshots } = useQuery({ queryKey: ['snapshots'], queryFn: async () => (await endpoints.snapshots.list()).data });
    const [fromId, setFromId] = useState('');
    const [toId, setToId] = useState('');

    const { data: diffs, isFetching } = useQuery({
        queryKey: ['diff', fromId, toId],
        queryFn: async () => {
            if (!fromId || !toId) return [];
            try { return (await endpoints.audit.diff({ from: fromId, to: toId })).data; }
            catch {
                // Mock Diff
                return [
                    { object_type: 'USER', object_key: 'jdoe', change_type: 'MODIFIED', diff_json: JSON.stringify({ old: { enabled: true }, new: { enabled: false }}, null, 2) },
                    { object_type: 'GROUP', object_key: 'Admins', change_type: 'ADDED', diff_json: JSON.stringify({ name: 'Admins' }, null, 2) },
                ];
            }
        },
        enabled: !!fromId && !!toId
    });

    return (
        <Card className="min-h-[500px]">
            <CardHeader>
                <CardTitle>Compare Snapshots</CardTitle>
            </CardHeader>
            <CardContent>
                <div className="flex gap-4 mb-6 items-end bg-slate-50 dark:bg-slate-900 p-4 rounded-lg">
                    <div className="flex-1">
                        <label className="block text-sm font-medium mb-1 dark:text-slate-300">Baseline Snapshot (Old)</label>
                        <select className="w-full p-2 rounded border dark:bg-slate-800 dark:border-slate-700 dark:text-slate-300" onChange={e => setFromId(e.target.value)} value={fromId}>
                            <option value="">Select...</option>
                            {snapshots?.map(s => <option key={s.id} value={s.id}>{new Date(s.taken_at).toLocaleString()} - {s.version}</option>)}
                        </select>
                    </div>
                    <div className="flex-1">
                        <label className="block text-sm font-medium mb-1 dark:text-slate-300">Target Snapshot (New)</label>
                        <select className="w-full p-2 rounded border dark:bg-slate-800 dark:border-slate-700 dark:text-slate-300" onChange={e => setToId(e.target.value)} value={toId}>
                            <option value="">Select...</option>
                            {snapshots?.map(s => <option key={s.id} value={s.id}>{new Date(s.taken_at).toLocaleString()} - {s.version}</option>)}
                        </select>
                    </div>
                    <Button disabled={!fromId || !toId}>Run Compare</Button>
                </div>

                {isFetching ? <div className="text-center p-10">Running delta analysis...</div> : (
                    <div className="space-y-4">
                        {diffs?.map((d: any, i: number) => (
                            <div key={i} className="border border-slate-200 dark:border-slate-700 rounded-md p-4">
                                <div className="flex items-center gap-2 mb-2">
                                    <Badge variant={d.change_type === 'ADDED' ? 'success' : d.change_type === 'DELETED' ? 'error' : 'warning'}>{d.change_type}</Badge>
                                    <span className="font-bold dark:text-slate-200">{d.object_type}: {d.object_key}</span>
                                </div>
                                <pre className="bg-slate-100 dark:bg-slate-950 p-2 text-xs rounded overflow-x-auto text-slate-800 dark:text-slate-400">
                                    {d.diff_json}
                                </pre>
                            </div>
                        ))}
                        {diffs && diffs.length === 0 && <div className="text-center text-slate-500">No changes detected between these snapshots.</div>}
                    </div>
                )}
            </CardContent>
        </Card>
    );
};
