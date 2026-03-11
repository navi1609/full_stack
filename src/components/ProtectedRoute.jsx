import { Navigate } from "react-router-dom";
import { ACCESS_TOKEN } from "../constants";

function ProtectedRoute({ children, role }) {

  const token = localStorage.getItem(ACCESS_TOKEN);
  const userRole = localStorage.getItem("role");

  // If no token → go to login
  if (!token) {
    return <Navigate to="/login" />;
  }

  // If role doesn't match → block access
  if (role && userRole !== role) {
    return <Navigate to="/login" />;
  }

  return children;
}

export default ProtectedRoute;