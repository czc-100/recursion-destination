import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import FundsPage from './pages/FundsPage';
import NotesPage from './pages/NotesPage';
import InvoicesPage from './pages/InvoicesPage';
import PurchaseOrdersPage from './pages/PurchaseOrdersPage';
import ExpensesPage from './pages/ExpensesPage';
import './styles/App.css';

const App: React.FC = () => {
  return (
    <Router>
      <Switch>
        <Route path="/funds" component={FundsPage} />
        <Route path="/notes" component={NotesPage} />
        <Route path="/invoices" component={InvoicesPage} />
        <Route path="/purchase-orders" component={PurchaseOrdersPage} />
        <Route path="/expenses" component={ExpensesPage} />
        <Route path="/" exact>
          <h1>Welcome to the Financial Management App</h1>
        </Route>
      </Switch>
    </Router>
  );
};

export default App;