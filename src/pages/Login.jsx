import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/axios";
import { ACCESS_TOKEN, REFRESH_TOKEN } from "../constants";

function Login() {

  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    username: "",
    password: "",
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleLogin = async (e) => {
    e.preventDefault();

    try {

      const res = await api.post("/api/login/", formData);

      // Save tokens
      localStorage.setItem(ACCESS_TOKEN, res.data.access);
      localStorage.setItem(REFRESH_TOKEN, res.data.refresh);

      // Save user info
      localStorage.setItem("username", res.data.username);
      localStorage.setItem("role", res.data.role);
      localStorage.setItem("department", res.data.department);

      // Redirect based on role
      if (res.data.role === "admin") {
        navigate("/admindashboard");
      } else {
        navigate("/userdashboard");
      }

    } catch (error) {
      alert("Invalid username or password");
      console.log(error);
    }
  };

  return (
    <div>

      <h2>Login</h2>

      <form onSubmit={handleLogin}>

        <input
          type="text"
          name="username"
          placeholder="Username"
          onChange={handleChange}
          required
        />

        <input
          type="password"
          name="password"
          placeholder="Password"
          onChange={handleChange}
          required
        />

        <button type="submit">Login</button>

      </form>

    </div>
  );
}

export default Login;