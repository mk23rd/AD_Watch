import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Button } from '../components/UI';
import { FileQuestion } from 'lucide-react';

export const NotFound = () => {
  const navigate = useNavigate();

  return (
    <div className="flex h-full flex-col items-center justify-center p-8 text-center animate-in fade-in duration-500">
      <div className="rounded-full bg-slate-100 p-6 dark:bg-slate-800">
        <FileQuestion className="h-12 w-12 text-slate-500 dark:text-slate-400" />
      </div>
      <h1 className="mt-6 text-3xl font-bold text-slate-900 dark:text-slate-50">Page Not Found</h1>
      <p className="mt-3 mb-8 text-lg text-slate-500 dark:text-slate-400 max-w-md">
        The page you are looking for might have been removed, had its name changed, or is temporarily unavailable.
      </p>
      <div className="flex gap-4">
        <Button onClick={() => navigate(-1)} variant="outline">Go Back</Button>
        <Button onClick={() => navigate('/')}>Return Home</Button>
      </div>
    </div>
  );
};
