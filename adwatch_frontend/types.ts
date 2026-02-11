export interface User {
  id: string;
  sam_account_name: string;
  display_name: string;
  email: string | null;
  enabled: boolean;
  last_logon: string | null;
  pwd_last_set: string | null;
  password_never_expires: boolean;
  locked_out: boolean;
  created_at: string;
  distinguished_name: string;
}

export interface Computer {
  id: string;
  name: string;
  dns_host_name: string;
  os_name: string;
  os_version: string;
  last_logon: string | null;
  ipv4: string | null;
  enabled: boolean;
  distinguished_name: string;
}

export interface Group {
  id: string;
  name: string;
  distinguished_name: string;
  is_privileged: boolean;
  members_count: number;
  description: string | null;
}

export interface GPO {
  id: string;
  display_name: string;
  guid: string;
  status: 'Enabled' | 'UserDisabled' | 'ComputerDisabled' | 'AllDisabled';
  created_at: string;
  links_count: number;
}

export interface Snapshot {
  id: string;
  domain_name: string;
  taken_at: string;
  status: 'SUCCESS' | 'RUNNING' | 'FAILED';
  version: string;
  notes?: string;
}

export interface AuditLog {
  id: string;
  object_type: 'USER' | 'GROUP' | 'COMPUTER' | 'GPO';
  object_key: string;
  change_type: 'ADDED' | 'MODIFIED' | 'DELETED';
  diff_json: string;
}

export interface AuthResponse {
  access: string;
  refresh: string;
}

export interface ApiError {
  message: string;
  status?: number;
}
