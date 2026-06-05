import { useState, useEffect } from 'react';
import { drinkAPI } from '../services/api';
import './Drinks.css';

export default function Drinks() {
  const [drinks, setDrinks] = useState([]);
  const [name, setName] = useState('');
  const [category, setCategory] = useState('');
  const [loading, setLoading] = useState(true);

  const fetchDrinks = async () => {
    try {
      const res = await drinkAPI.getAll();
      setDrinks(res.data);
    } catch (err) {
      console.error('Error fetching drinks:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDrinks();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!name.trim()) return;

    try {
      await drinkAPI.create({
        name: name.trim(),
        category: category.trim() || null,
      });
      setName('');
      setCategory('');
      fetchDrinks();
    } catch (err) {
      console.error('Error creating drink:', err);
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="drinks-container">
      <h1>🍷 Drinks</h1>

      <form onSubmit={handleSubmit} className="form">
        <input
          type="text"
          placeholder="Drink name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />
        <input
          type="text"
          placeholder="Category (optional)"
          value={category}
          onChange={(e) => setCategory(e.target.value)}
        />
        <button type="submit">Add Drink</button>
      </form>

      <div className="drinks-list">
        {drinks.map((drink) => (
          <div key={drink.id} className="drink-card">
            <h3>{drink.name}</h3>
            <p className="category">{drink.category || 'No category'}</p>
            <p className="id">ID: {drink.id}</p>
          </div>
        ))}
      </div>
      {drinks.length === 0 && <p className="empty">No drinks yet</p>}
    </div>
  );
}
