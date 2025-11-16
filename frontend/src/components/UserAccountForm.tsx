import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './UserAccountForm.css';

interface UserAccount {
  id: number;
  name: string;
  email: string;
  status: 'active' | 'inactive';
  employeeId: number;
}

interface UserAccountFormProps {
  userId: number;
}

const UserAccountForm: React.FC<UserAccountFormProps> = ({ userId }) => {
  const [userAccount, setUserAccount] = useState<UserAccount | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [formData, setFormData] = useState<Omit<UserAccount, 'id'>>({
    name: '',
    email: '',
    status: 'active',
    employeeId: 0,
  });

  useEffect(() => {
    const fetchUserAccount = async () => {
      try {
        const response = await axios.get(`/api/users/${userId}`);
        setUserAccount(response.data);
        setFormData({
          name: response.data.name,
          email: response.data.email,
          status: response.data.status,
          employeeId: response.data.employeeId,
        });
      } catch (err) {
        setError('Failed to fetch user account details.');
      }
    };

    fetchUserAccount();
  }, [userId]);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await axios.put(`/api/users/${userId}`, formData);
      alert('User account updated successfully.');
    } catch (err) {
      setError('Failed to update user account.');
    }
  };

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (!userAccount) {
    return <div>Loading...</div>;
  }

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>Name:</label>
        <input
          type="text"
          name="name"
          value={formData.name}
          onChange={handleChange}
          required
        />
      </div>
      <div>
        <label>Email:</label>
        <input
          type="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          required
        />
      </div>
      <div>
        <label>Status:</label>
        <label>
          <input
            type="radio"
            name="status"
            value="active"
            checked={formData.status === 'active'}
            onChange={handleChange}
          />
          Active
        </label>
        <label>
          <input
            type="radio"
            name="status"
            value="inactive"
            checked={formData.status === 'inactive'}
            onChange={handleChange}
          />
          Inactive
        </label>
      </div>
      <div>
        <label>Employee ID:</label>
        <select
          name="employeeId"
          value={formData.employeeId}
          onChange={handleChange}
          required
        >
          <option value="0">Select Employee</option>
          {/* Add employee options here */}
        </select>
      </div>
      <button type="submit">Update Account</button>
    </form>
  );
};

export default UserAccountForm;