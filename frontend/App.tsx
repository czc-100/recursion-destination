import React, { useEffect, useState } from 'react';
import axios from 'axios';
import TaskList from './components/TaskList';
import TimeEntryForm from './components/TimeEntryForm';
import './App.css';

interface Task {
    id: number;
    title: string;
    notes: string;
}

const App: React.FC = () => {
    const [tasks, setTasks] = useState<Task[]>([]);
    const [loading, setLoading] = useState<boolean>(true);

    const fetchTasks = async () => {
        try {
            const response = await axios.get('/api/tasks');
            setTasks(response.data);
        } catch (error) {
            console.error('Error fetching tasks:', error);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchTasks();
    }, []);

    return (
        <div className="App">
            <h1>Task Management</h1>
            {loading ? (
                <p>Loading tasks...</p>
            ) : (
                <>
                    <TaskList tasks={tasks} />
                    <TimeEntryForm />
                </>
            )}
        </div>
    );
};

export default App;