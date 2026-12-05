import { useEffect, useState } from "react";
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";

const BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [attempts, setAttempts] = useState([]);
  const [stats, setStats] = useState({ per_hour: [], top_usernames: [] });
  const [error, setError] = useState(null);

  useEffect(() => {
    Promise.all([
      fetch(`${BASE_URL}/attempts`).then((r) => {
        if (!r.ok) throw new Error(`/attempts returned ${r.status}`);
        return r.json();
      }),
      fetch(`${BASE_URL}/stats`).then((r) => {
        if (!r.ok) throw new Error(`/stats returned ${r.status}`);
        return r.json();
      }),
    ])
      .then(([attemptData, statsData]) => {
        setAttempts(attemptData);
        setStats(statsData);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div style={{ fontFamily: "sans-serif", padding: "2rem", maxWidth: "1000px", margin: "0 auto" }}>
      <h1>Honeypot Dashboard</h1>
      <p>Total attempts: {attempts.length}</p>

      {error && <p style={{ color: "red" }}>Could not load data: {error}</p>}

      <h2>Attempts per hour</h2>
      <div style={{ width: "100%", height: 250 }}>
        <ResponsiveContainer>
          <BarChart data={stats.per_hour}>
            <XAxis dataKey="hour" />
            <YAxis allowDecimals={false} />
            <Tooltip />
            <Bar dataKey="count" fill="#4f8cff" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <h2>Top usernames</h2>
      <div style={{ width: "100%", height: 250 }}>
        <ResponsiveContainer>
          <BarChart data={stats.top_usernames} layout="vertical">
            <XAxis type="number" allowDecimals={false} />
            <YAxis type="category" dataKey="username" width={100} />
            <Tooltip />
            <Bar dataKey="count" fill="#e5534b" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <h2>Recent attempts</h2>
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