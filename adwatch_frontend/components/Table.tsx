import React from 'react';

export const Table = ({ columns, data, loading }: any) => {
  if (loading) return <div className="p-8 text-center text-slate-500">Loading data...</div>;
  if (!data || data.length === 0) return <div className="p-8 text-center text-slate-500">No records found.</div>;

  return (
    <div className="w-full overflow-auto rounded-md border border-slate-200 dark:border-slate-800">
      <table className="w-full text-sm text-left">
        <thead className="bg-slate-50 text-slate-500 dark:bg-slate-900 dark:text-slate-400">
          <tr>
            {columns.map((col: any) => (
              <th key={col.key} className="px-4 py-3 font-medium">{col.label}</th>
            ))}
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-200 dark:divide-slate-800 bg-white dark:bg-slate-950">
          {data.map((row: any, idx: number) => (
            <tr key={idx} className="hover:bg-slate-50 dark:hover:bg-slate-900/50">
              {columns.map((col: any) => (
                <td key={col.key} className="px-4 py-3 text-slate-700 dark:text-slate-300">
                   {col.render ? col.render(row) : row[col.key]}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};
