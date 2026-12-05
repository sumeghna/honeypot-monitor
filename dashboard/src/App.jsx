import { useEffect, useState } from "react";

const API_URL = "http://127.0.0.1:8000/attempts";

function App() {
  const [attempts, setAttempts] = useState([]);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(API_URL)
      .then((res) => {
        if (!res.ok) throw new Error(`API returned ${res.status}`);
        return res.json();
      })
      .then((data) => setAttempts(data))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div style={{ fontFamily: "sans-serif", padding: "2rem" }}>
      <h1>Honeypot Dashboard</h1>
      <p>Total attempts: {attempts.length}</p>

      {error && <p style={{ color: "red" }}>Could not load data: {error}</p>}

      <table style={{ borderCollapse: "collapse", width: "100%" }}>
        <thead>
          <tr>
            <th style={cell}>Time (UTC)</th>
            <th style={cell}>IP</th>
            <th style={cell}>Username</th>
          </tr>
        </thead>
        <tbody>
          {attempts.map((a) => (
            <tr key={a.id}>
              <td style={cell}>{a.timestamp}</td>
              <td style={cell}>{a.ip}</td>
              <td style={cell}>{a.username}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

const cell = { border: "1px solid #ccc", padding: "6px", textAlign: "left" };

export default App;