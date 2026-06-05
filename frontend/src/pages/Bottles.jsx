import { useState, useEffect } from 'react';
import { bottleAPI, drinkAPI } from '../services/api';
import './Bottles.css';

export default function Bottles() {
  const [bottles, setBottles] = useState([]);
  const [drinks, setDrinks] = useState([]);
  const [drinkId, setDrinkId] = useState('');
  const [volume, setVolume] = useState(750);
  const [remaining, setRemaining] = useState(750);
  const [loading, setLoading] = useState(true);

  const fetchData = async () => {
    try {
      const [bottlesRes, drinksRes] = await Promise.all([
        bottleAPI.getAll(),
        drinkAPI.getAll(),
      ]);
      setBottles(bottlesRes.data);
      setDrinks(drinksRes.data);
      if (drinksRes.data.length > 0) {
        setDrinkId(drinksRes.data[0].id);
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
    if (!drinkId) return;

    try {
      await bottleAPI.create({
        drink_id: parseInt(drinkId),
        volume,
        remaining,
      });
      setVolume(750);
      setRemaining(750);
      fetchData();
    } catch (err) {
      console.error('Error creating bottle:', err);
    }
  };

  const drinkMap = drinks.reduce((acc, d) => ({ ...acc, [d.id]: d }), {});

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="bottles-container">
      <h1>📦 Bottles</h1>

      <form onSubmit={handleSubmit} className="form">
        <select
          value={drinkId}
          onChange={(e) => setDrinkId(e.target.value)}
          required
        >
          <option value="">Select a drink</option>
          {drinks.map((d) => (
            <option key={d.id} value={d.id}>
              {d.name}
            </option>
          ))}
        </select>
        <input
          type="number"
          placeholder="Volume (ml)"
          value={volume}
          onChange={(e) => setVolume(parseInt(e.target.value))}
          min={100}
          step={50}
        />
        <input
          type="number"
          placeholder="Remaining (ml)"
          value={remaining}
          onChange={(e) => setRemaining(parseInt(e.target.value))}
          min={0}
          max={volume}
          step={10}
        />
        <button type="submit">Add Bottle</button>
      </form>

      <div className="bottles-list">
        {bottles.map((bottle) => {
          const drink = drinkMap[bottle.drink_id];
          const percentage = (bottle.remaining / bottle.volume) * 100;
          return (
            <div key={bottle.id} className="bottle-card">
              <h3>{drink?.name || 'Unknown'}</h3>
              <div className="bottle-info">
                <p>Volume: {bottle.volume} ml</p>
                <p>Remaining: {bottle.remaining.toFixed(1)} ml</p>
              </div>
              <div className="progress-bar">
                <div
                  className="progress-fill"
                  style={{ width: `${percentage}%` }}
                ></div>
              </div>
              <p className="percentage">{percentage.toFixed(1)}%</p>
            </div>
          );
        })}
      </div>
      {bottles.length === 0 && <p className="empty">No bottles yet</p>}
    </div>
  );
}
