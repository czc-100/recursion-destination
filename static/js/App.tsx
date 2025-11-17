import React, { useEffect, useState } from 'react';
import Dashboard from './Dashboard';
import './App.css';

interface DashboardData {
  id: number;
  title: string;
  content: string;
}

const App: React.FC = () => {
  const [data, setData] = useState<DashboardData[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch('/dashboard');
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        const result: DashboardData[] = await response.json();
        setData(result);
      } catch (error) {
        setError(error instanceof Error ? error.message : 'An unknown error occurred');
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return <div>Loading...</div>;
  }

  if (error) {
    return <div>Error: {error}</div>;
  }

  return <Dashboard data={data} />;
};

export default App;