import { useEffect, useState } from "react";
import api from "../api/axios";
import { useNavigate } from "react-router-dom";

function UserDashboard() {
  const navigate = useNavigate();
  const [tasks, setTasks] = useState([]);
  const [sessions, setSessions] = useState([]);
  const [message, setMessage] = useState("");
  const username = localStorage.getItem("username");
 
  const handleLogout = () => {
    localStorage.clear();
    navigate("/login");
  };

  useEffect(() => {
    fetchTasks();
    fetchSessions();
  }, []);

  const fetchTasks = async () => {
    try {
      const res = await api.get("/api/task/my-tasks/");
      setTasks(res.data);
    } catch (error) {
      console.log("Task fetch error:", error);
    }
  };

  const fetchSessions = async () => {
    try {
      const res = await api.get("/api/work/my-sessions/");
      setSessions(res.data);
    } catch (error) {
      console.log("Session fetch error:", error);
    }
  };

  const startSession = async () => {
  try {
    const res = await api.post("/api/work/start/");

    setMessage(res.data.message || "Session started successfully");

  } 
  catch (error) {
  if (error.response && error.response.data) {
    const data = error.response.data;
    const msg =
      data.message ||
      data.error ||
      Object.values(data)[0]; // grab the first error string
    setMessage(msg);
  } else {
    setMessage("Something went wrong");
  }
}

};

  const endSession = async () => {
  try {

    const res = await api.post("/api/work/end/");

    setMessage(res.data.message || "Session ended successfully");

  } catch (error) {

    if (error.response && error.response.data) {
      setMessage(error.response.data.error || error.response.data.message);
    } else {
      setMessage("Something went wrong");
    }

  }
};

  return (
    <div style={{ padding: "20px" }}>

      <h1>Hey {username}</h1>
      <button onClick={handleLogout}>Logout</button>

      <hr/>

      <button onClick={startSession}>Start Session</button>
      <button onClick={endSession} style={{ marginLeft: "10px" }}>
        End Session
      </button>
      {message && (
        <p style={{ color: "red", marginTop: "10px" }}>
      {message}
  </p>)}
      <hr />

      <h2>My Tasks</h2>

      {tasks.length === 0 ? (
        <p>No tasks assigned</p>
      ) : (
        tasks.map((task) => (
          <div key={task.id}>
            <p><b>{task.title}</b></p>
            <p>Status: {task.status}</p>
          </div>
        ))
      )}

      <hr />

      <h2>My Sessions</h2>

      {sessions.length === 0 ? (
        <p>No sessions found</p>
      ) : (
        sessions.map((session) => (
          <div key={session.id}>
            <p>Start: {session.start_time}</p>
            <p>End: {session.end_time || "Active"}</p>
          </div>
        ))
      )}

    </div>
  );
}

export default UserDashboard;