import { useEffect, useState } from "react";
import api from "../api/axios";
import { useNavigate } from "react-router-dom";

function AdminDashboard() {
  const [data, setData] = useState(null);
  const navigate = useNavigate();

  const fetchDashboard = async () => {
    try {
      const res = await api.get("api/analytics/admin-dashbaord/");
      setData(res.data);
    } catch (error) {
      console.error(error);
    }
  };

  const logout = () => {
    localStorage.clear();
    navigate("/login");
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (!data) return <p>Loading...</p>;

  return (
    <div style={{ padding: "30px" }}>
      <h1>Admin Dashboard</h1>

      <button onClick={logout}>Logout</button>

      <div style={{ marginTop: "30px" }}>
        <h2>System Overview</h2>

        <p>Total Employees: {data.total_employees}</p>
        <p>Total Tasks: {data.total_tasks}</p>
        <p>Completed Tasks: {data.completed_tasks}</p>
        <p>Pending Tasks: {data.pending_tasks}</p>
        <p>Overdue Tasks: {data.overdue_tasks}</p>
        <p>Active Sessions: {data.active_sessions}</p>
      </div>
    </div>
  );
}

export default AdminDashboard;