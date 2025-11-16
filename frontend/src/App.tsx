import React, { useEffect, useState } from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import UserAccountForm from './components/UserAccountForm';
import './App.css';

interface UserAccount {
  id: number;
  username: string;
  email: string;
}

const App: React.FC = () => {
  const [userAccount, setUserAccount] = useState<UserAccount | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchUserAccount = async () => {
      try {
        const response = await fetch('/api/user/account');
        if (!response.ok) {
          throw new Error('Failed to fetch user account data');
        }
        const data: UserAccount = await response.json();
        setUserAccount(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchUserAccount();
  }, []);

  if (loading) {
    return <div>Loading...</div>;
  }

  if (error) {
    return <div>Error: {error}</div>;
  }

  return (
    <Router>
      <Switch>
        <Route path="/user-account">
          <UserAccountForm userAccount={userAccount} />
        </Route>
        <Route path="/">
          <div>Welcome to the User Account Management App</div>
        </Route>
      </Switch>
    </Router>
  );
};

export default App;