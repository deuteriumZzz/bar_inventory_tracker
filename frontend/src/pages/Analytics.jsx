import { useState, useEffect } from 'react';
import {
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import { saleAPI, bottleAPI, drinkAPI } from '../services/api';
import './Analytics.css';

const COLORS = ['#8884d8', '#82ca9d', '#ffc658', '#ff7c7c', '#8dd1e1', '#d084d0'];

export default function Analytics() {
  const [sales, setSales] = useState([]);
  const [bottles, setBottles] = useState([]);
  const [drinks, setDrinks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [salesRes, bottlesRes, drinksRes] = await Promise.all([
          saleAPI.getAll(),
          bottleAPI.getAll(),
          drinkAPI.getAll(),
        ]);
        setSales(salesRes.data);
        setBottles(bottlesRes.data);
        setDrinks(drinksRes.data);
      } catch (err) {
        console.error('Error fetching analytics data:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) return <div className="loading">Loading...</div>;

  const drinkMap = drinks.reduce((acc, d) => ({ ...acc, [d.id]: d }), {});
  const bottleMap = bottles.reduce((acc, b) => ({ ...acc, [b.id]: b }), {});

  // Sales by drink
  const salesByDrink = {};
  sales.forEach((sale) => {
    const bottle = bottleMap[sale.bottle_id];
    if (bottle) {
      const drink = drinkMap[bottle.drink_id];
      const drinkName = drink?.name || 'Unknown';
      salesByDrink[drinkName] = (salesByDrink[drinkName] || 0) + sale.amount;
    }
  });

  const salesData = Object.entries(salesByDrink).map(([name, value]) => ({
    name,
    value,
  }));

  // Remaining by drink
  const remainingByDrink = {};
  bottles.forEach((bottle) => {
    const drink = drinkMap[bottle.drink_id];
    const drinkName = drink?.name || 'Unknown';
    remainingByDrink[drinkName] =
      (remainingByDrink[drinkName] || 0) + bottle.remaining;
  });

  const remainingData = Object.entries(remainingByDrink).map(([name, value]) => ({
    name,
    value: parseFloat(value.toFixed(1)),
  }));

  return (
    <div className="analytics-container">
      <h1>📊 Analytics</h1>

      <div className="charts-grid">
        {salesData.length > 0 && (
          <div className="chart-card">
            <h2>Sales by Drink</h2>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={salesData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}ml`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {salesData.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        )}

        {remainingData.length > 0 && (
          <div className="chart-card">
            <h2>Remaining Volume by Drink</h2>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={remainingData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="value" fill="#82ca9d" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>

      <div className="stats-summary">
        <h2>Summary</h2>
        <div className="summary-grid">
          <div className="summary-item">
            <span>Total Sales</span>
            <strong>{sales.length}</strong>
          </div>
          <div className="summary-item">
            <span>Total Volume Sold</span>
            <strong>
              {sales.reduce((sum, s) => sum + s.amount, 0).toFixed(0)} ml
            </strong>
          </div>
          <div className="summary-item">
            <span>Total Remaining</span>
            <strong>
              {bottles.reduce((sum, b) => sum + b.remaining, 0).toFixed(0)} ml
            </strong>
          </div>
          <div className="summary-item">
            <span>Bottles in Stock</span>
            <strong>{bottles.length}</strong>
          </div>
        </div>
      </div>
    </div>
  );
}
