import { useState, useEffect } from 'react';
import { saleAPI, bottleAPI, drinkAPI } from '../services/api';
import './Sales.css';

export default function Sales() {
  const [sales, setSales] = useState([]);
  const [bottles, setBottles] = useState([]);
  const [drinks, setDrinks] = useState([]);
  const [bottleId, setBottleId] = useState('');
  const [amount, setAmount] = useState(50);
  const [loading, setLoading] = useState(true);

  const fetchData = async () => {
    try {
      const [salesRes, bottlesRes, drinksRes] = await Promise.all([
        saleAPI.getAll(),
        bottleAPI.getAll(),
        drinkAPI.getAll(),
      ]);
      setSales(salesRes.data);
      setBottles(bottlesRes.data.filter((b) => b.remaining > 0));
      setDrinks(drinksRes.data);
      if (bottlesRes.data.length > 0) {
        setBottleId(bottlesRes.data[0].id);
      }
    } catch (err) {
      console.error('Error fetching data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!bottleId || amount <= 0) return;

    try {
      await saleAPI.create({
        bottle_id: parseInt(bottleId),
        amount,
      });
      setAmount(50);
      fetchData();
    } catch (err) {
      console.error('Error creating sale:', err);
    }
  };

  const drinkMap = drinks.reduce((acc, d) => ({ ...acc, [d.id]: d }), {});
  const bottleMap = bottles.reduce((acc, b) => ({ ...acc, [b.id]: b }), {});

  if (loading) return <div className="loading">Loading...</div>;

  const availableBottles = bottles.filter((b) => b.remaining > 0);

  return (
    <div className="sales-container">
      <h1>💰 Sales</h1>

      <form onSubmit={handleSubmit} className="form">
        <select
          value={bottleId}
          onChange={(e) => setBottleId(e.target.value)}
          required
        >
          <option value="">Select a bottle</option>
          {availableBottles.map((b) => {
            const drink = drinkMap[b.drink_id];
            return (
              <option key={b.id} value={b.id}>
                {drink?.name} ({b.remaining.toFixed(1)} ml remaining)
              </option>
            );
          })}
        </select>
        <input
          type="number"
          placeholder="Amount (ml)"
          value={amount}
          onChange={(e) => setAmount(parseInt(e.target.value))}
          min={1}
          max={1000}
        />
        <button type="submit">Record Sale</button>
      </form>

      <div className="sales-list">
        <h2>Recent Sales</h2>
        {sales.length > 0 ? (
          <table className="sales-table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Drink</th>
                <th>Amount (ml)</th>
              </tr>
            </thead>
            <tbody>
              {sales.map((sale) => {
                const bottle = bottleMap[sale.bottle_id];
                const drink = bottle
                  ? drinkMap[bottle.drink_id]
                  : null;
                return (
                  <tr key={sale.id}>
                    <td>{new Date(sale.date).toLocaleString()}</td>
                    <td>{drink?.name || 'Unknown'}</td>
                    <td>{sale.amount}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        ) : (
          <p className="empty">No sales yet</p>
        )}
      </div>
    </div>
  );
}
