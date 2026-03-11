import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/axios";

function Signup() {

  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    username: "",
    email: "",
    password: "",
    department: ""
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSignup = async (e) => {
    e.preventDefault();

    try {

      const payload = {
        ...formData,
        role: "employee"   // force role to employee
      };

      await api.post("/api/register/", payload);

      alert("Account created successfully");

      navigate("/login");

    } catch (error) {
      console.log(error);
      alert("Signup failed");
    }
  };

  return (
    <div>

      <h2>Employee Signup</h2>

      <form onSubmit={handleSignup}>

        <input
          type="text"
          name="username"
          placeholder="Username"
          onChange={handleChange}
          required
        />

        <input
          type="email"
          name="email"
          placeholder="Email"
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

        <input
          type="text"
          name="department"
          placeholder="Department"
          onChange={handleChange}
          required
        />

        <button type="submit">Register</button>

      </form>

    </div>
  );
}

export default Signup;