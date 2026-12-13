
import { Search, Bell, ChevronDown } from 'lucide-react'
import { useLocation } from 'react-router-dom'

const pageTitles = {
  '/': 'Dashboard',
  '/products': 'Products',
  '/inventory': 'Inventory',
  '/sales': 'Sales',
  '/customers': 'Customers',
  '/suppliers': 'Suppliers',
  '/expenses': 'Expenses',
  '/reports': 'Reports',
  '/settings': 'Settings',
}

function Topbar() {
  const location = useLocation()
  const pageTitle = pageTitles[location.pathname] || 'MerkatoOS'

  return (
    <header className="topbar">
      <div className="topbar-title">
        <h1>{pageTitle}</h1>
        <p>Welcome back! Here's what's happening in your store.</p>
      </div>

      <div className="topbar-actions">
        <div className="search-box">
          <Search size={18} />
          <input
            type="text"
            placeholder="Search anything..."
          />
        </div>

        <button className="notification-button" type="button">
          <Bell size={20} />
          <span className="notification-dot"></span>
        </button>

        <button className="topbar-profile" type="button">
          <div className="profile-avatar">A</div>
          <div className="profile-info">
            <strong>Admin User</strong>
            <span>Administrator</span>
          </div>
          <ChevronDown size={16} />
        </button>
      </div>
    </header>
  )
}

export default Topbar
