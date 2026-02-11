import React, { useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { endpoints } from '../api';
import { useStore } from '../store';
import { Card, CardContent, CardHeader, CardTitle, Badge, Input, Button } from '../components/UI';
import { Table } from '../components/Table';
import { Search, Download, Filter } from 'lucide-react';

// --- Users Page ---
export const UsersPage = () => {
  const { activeSnapshotId } = useStore();
  const [filter, setFilter] = useState('');

  const { data, isLoading } = useQuery({
    queryKey: ['users', activeSnapshotId],
    queryFn: async () => {
      // Mock Data Fallback
      try {
        const res = await endpoints.users.list({ snapshot: activeSnapshotId });
        return res.data;
      } catch {
        return Array.from({ length: 20 }).map((_, i) => ({
          sam_account_name: `user.doe.${i}`,
          display_name: `John Doe ${i}`,
          enabled: i % 5 !== 0,
          email: `user${i}@corp.local`,
          last_logon: new Date().toISOString(),
          password_never_expires: i % 2 === 0
        }));
      }
    },
    enabled: !!activeSnapshotId
  });

  const filteredData = data?.filter((u: any) => 
    u.sam_account_name.toLowerCase().includes(filter.toLowerCase()) || 
    u.display_name.toLowerCase().includes(filter.toLowerCase())
  );

  const columns = [
    { key: 'sam_account_name', label: 'Username', render: (row: any) => <span className="font-medium text-brand-600 dark:text-brand-400">{row.sam_account_name}</span> },
    { key: 'display_name', label: 'Display Name' },
    { key: 'enabled', label: 'Status', render: (row: any) => row.enabled ? <Badge variant="success">Enabled</Badge> : <Badge variant="error">Disabled</Badge> },
    { key: 'email', label: 'Email' },
    { key: 'last_logon', label: 'Last Logon', render: (row: any) => row.last_logon ? new Date(row.last_logon).toLocaleDateString() : '-' },
    { key: 'password_never_expires', label: 'Pwd Options', render: (row: any) => row.password_never_expires && <Badge variant="warning">No Expiry</Badge> }
  ];

  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between">
        <CardTitle>Users Inventory</CardTitle>
        <div className="flex gap-2">
          <div className="relative">
            <Search className="absolute left-2.5 top-2.5 h-4 w-4 text-slate-500" />
            <Input className="pl-9 w-[250px]" placeholder="Search users..." value={filter} onChange={e => setFilter(e.target.value)} />
          </div>
          <Button variant="outline"><Download className="h-4 w-4 mr-2" /> Export</Button>
        </div>
      </CardHeader>
      <CardContent>
        <Table columns={columns} data={filteredData} loading={isLoading} />
      </CardContent>
    </Card>
  );
};

// --- Computers Page ---
export const ComputersPage = () => {
  const { activeSnapshotId } = useStore();
  
  const { data, isLoading } = useQuery({
    queryKey: ['computers', activeSnapshotId],
    queryFn: async () => {
       try {
        const res = await endpoints.computers.list({ snapshot: activeSnapshotId });
        return res.data;
       } catch {
        return Array.from({ length: 10 }).map((_, i) => ({
            name: `WORKSTATION-${i}`,
            os_name: 'Windows 10 Pro',
            os_version: '10.0.19045',
            enabled: true,
            ipv4: `192.168.1.${100+i}`
        }));
       }
    },
    enabled: !!activeSnapshotId
  });

  const columns = [
    { key: 'name', label: 'Computer Name', render: (r: any) => <span className="font-mono">{r.name}</span> },
    { key: 'os_name', label: 'OS' },
    { key: 'os_version', label: 'Version' },
    { key: 'ipv4', label: 'IP Address' },
    { key: 'enabled', label: 'Status', render: (r: any) => r.enabled ? <Badge variant="success">Active</Badge> : <Badge>Disabled</Badge> }
  ];

  return (
    <Card>
      <CardHeader>
        <CardTitle>Computers Inventory</CardTitle>
      </CardHeader>
      <CardContent>
        <Table columns={columns} data={data} loading={isLoading} />
      </CardContent>
    </Card>
  );
};

// --- Groups Page ---
export const GroupsPage = () => {
  const { activeSnapshotId } = useStore();
  const [showPrivileged, setShowPrivileged] = useState(false);

  const { data, isLoading } = useQuery({
    queryKey: ['groups', activeSnapshotId, showPrivileged],
    queryFn: async () => {
        try {
            const res = await endpoints.groups.list({ snapshot: activeSnapshotId, privileged: showPrivileged });
            return res.data;
        } catch {
            return [
                { name: 'Domain Admins', is_privileged: true, members_count: 5, dn: 'CN=Domain Admins,CN=Users,DC=corp' },
                { name: 'Enterprise Admins', is_privileged: true, members_count: 2, dn: 'CN=Enterprise Admins,CN=Users,DC=corp' },
                { name: 'Marketing Users', is_privileged: false, members_count: 45, dn: 'CN=Marketing,OU=Depts,DC=corp' },
            ]
        }
    },
    enabled: !!activeSnapshotId
  });

  const filtered = showPrivileged ? data?.filter((g: any) => g.is_privileged) : data;

  const columns = [
    { key: 'name', label: 'Group Name', render: (r: any) => <div className="font-medium flex items-center gap-2">{r.name} {r.is_privileged && <Badge variant="warning">Privileged</Badge>}</div> },
    { key: 'dn', label: 'Distinguished Name', render: (r: any) => <span className="text-xs text-slate-500 font-mono">{r.dn}</span> },
    { key: 'members_count', label: 'Members' }
  ];

  return (
    <Card>
      <CardHeader className="flex flex-row justify-between">
        <CardTitle>Groups</CardTitle>
        <Button 
            variant={showPrivileged ? 'primary' : 'outline'}
            onClick={() => setShowPrivileged(!showPrivileged)}
            size="sm"
        >
            <Filter className="h-4 w-4 mr-2" />
            Privileged Only
        </Button>
      </CardHeader>
      <CardContent>
        <Table columns={columns} data={filtered} loading={isLoading} />
      </CardContent>
    </Card>
  );
};

export const GPOPage = () => {
  const { activeSnapshotId } = useStore();
  const { data, isLoading } = useQuery({
      queryKey: ['gpo', activeSnapshotId],
      queryFn: async () => {
          try {
              const res = await endpoints.gpo.list({ snapshot: activeSnapshotId });
              return res.data;
          } catch {
              return [
                  { display_name: 'Default Domain Policy', guid: '{31B2F340-016D-11D2-945F-00C04FB984F9}', status: 'Enabled' },
                  { display_name: 'Workstation Security', guid: '{AABBCC-1234}', status: 'UserDisabled' }
              ]
          }
      },
      enabled: !!activeSnapshotId
  });

  const columns = [
      { key: 'display_name', label: 'GPO Name' },
      { key: 'guid', label: 'GUID', render: (r: any) => <span className="font-mono text-xs">{r.guid}</span> },
      { key: 'status', label: 'Status', render: (r: any) => <Badge>{r.status}</Badge> }
  ];

  return (
      <Card>
          <CardHeader><CardTitle>Group Policy Objects</CardTitle></CardHeader>
          <CardContent><Table columns={columns} data={data} loading={isLoading} /></CardContent>
      </Card>
  )
}
