import { useState, useEffect } from 'react';
import { saleAPI, bottleAPI } from '../services/api';
import './Dashboard.css';

export default function Dashboard() {
  const [sales, setSales] = useState([]);
  const [bottles, setBottles] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [salesRes, bottlesRes] = await Promise.all([
          saleAPI.getAll(),
          bottleAPI.getAll(),
        ]);
        setSales(salesRes.data);
        setBottles(bottlesRes.data);
      } catch (err) {
        console.error('Error fetching dashboard data:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  const totalSold = sales.reduce((sum, s) => sum + s.amount, 0);
  const totalRemaining = bottles.reduce((sum, b) => sum + b.remaining, 0);
  const totalVolume = bottles.reduce((sum, b) => sum + b.volume, 0);

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="dashboard">
      <h1>🍸 Dashboard</h1>
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-value">{sales.length}</div>
          <div className="stat-label">Total Sales</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{totalSold.toFixed(0)} ml</div>
          <div className="stat-label">Sold Volume</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{totalRemaining.toFixed(0)} ml</div>
          <div className="stat-label">Remaining</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{bottles.length}</div>
          <div className="stat-label">Bottles</div>
        </div>
      </div>
    </div>
  );
}
