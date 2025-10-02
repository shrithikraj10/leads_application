import axios from "axios";

const API_URL = "http://127.0.0.1:8000/api";

export const login = async (username: string, password: string) => {
  const response = await axios.post(`${API_URL}/login`, { username, password });
  return response.data; // { access_token, token_type }
};

export const getProtected = async (token: string) => {
  const response = await axios.get(`${API_URL}/protected`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
  return response.data;
};
