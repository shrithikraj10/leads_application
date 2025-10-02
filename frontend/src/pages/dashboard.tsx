import React, { useEffect, useState } from "react";
import { getProtected } from "../api/api";
import { useNavigate } from "react-router-dom";

const Dashboard: React.FC = () => {
  const [user, setUser] = useState<any>(null);
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      navigate("/");
      return;
    }

    getProtected(token)
      .then((data) => setUser(data.user))
      .catch(() => {
        localStorage.removeItem("token");
        navigate("/");
      });
  }, [navigate]);

  if (!user) return <p>Loading...</p>;

  return (
    <div style={{ maxWidth: "400px", margin: "50px auto" }}>
      <h2>Dashboard</h2>
      <p>Welcome, {user.full_name}</p>
      <p>Email: {user.email}</p>
      <button
        onClick={() => {
          localStorage.removeItem("token");
          navigate("/");
        }}
      >
        Logout
      </button>
    </div>
  );
};

export default Dashboard;
