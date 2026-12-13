
function Dashboard() {
  return (
    <div className="dashboard">
      <div className="dashboard-heading">
        <div>
          <h2>Store Overview</h2>
          <p>Here's an overview of your business performance.</p>
        </div>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <span>Total Products</span>
          <h3>0</h3>
          <p>Products registered</p>
        </div>

        <div className="stat-card">
          <span>Total Sales</span>
          <h3>ETB 0.00</h3>
          <p>Sales recorded</p>
        </div>

        <div className="stat-card">
          <span>Total Customers</span>
          <h3>0</h3>
          <p>Registered customers</p>
        </div>

        <div className="stat-card">
          <span>Low Stock Items</span>
          <h3>0</h3>
          <p>Items requiring attention</p>
        </div>
      </div>

      <div className="dashboard-placeholder">
        <h3>Welcome to MerkatoOS</h3>
        <p>
          Your business management dashboard is being set up.
          Business statistics will appear here once the modules
          are connected to the backend.
        </p>
      </div>
    </div>
  )
}

export default Dashboard
