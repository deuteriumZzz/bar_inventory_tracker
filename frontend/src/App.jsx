import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Drinks from './pages/Drinks';
import Bottles from './pages/Bottles';
import Sales from './pages/Sales';
import Analytics from './pages/Analytics';
import './App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-container">
            <Link to="/" className="nav-logo">
              🍸 Bar Inventory Tracker
            </Link>
            <div className="nav-menu">
              <Link to="/" className="nav-link">
                Dashboard
              </Link>
              <Link to="/drinks" className="nav-link">
                Drinks
              </Link>
              <Link to="/bottles" className="nav-link">
                Bottles
              </Link>
              <Link to="/sales" className="nav-link">
                Sales
              </Link>
              <Link to="/analytics" className="nav-link">
                Analytics
              </Link>
            </div>
          </div>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/drinks" element={<Drinks />} />
            <Route path="/bottles" element={<Bottles />} />
            <Route path="/sales" element={<Sales />} />
            <Route path="/analytics" element={<Analytics />} />
          </Routes>
        </main>

        <footer className="footer">
          <p>&copy; 2026 Bar Inventory Tracker. All rights reserved.</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
