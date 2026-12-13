
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import MainLayout from './components/layout/MainLayout'
import Dashboard from './pages/dashboard/Dashboard'
import Products from './pages/products/Products'
import './App.css'
import Inventory from './pages/inventory/Inventory'
import Sales from './pages/sales/Sales'
import Customers from './pages/customers/Customers'
import Suppliers from './pages/suppliers/Suppliers'
import Expenses from './pages/expenses/Expenses'
import Reports from './pages/reports/Reports'
import Settings from './pages/settings/Settings'
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<MainLayout />}>
          <Route path="/" element={<Dashboard />} />
          <Route path="/products" element={<Products />} />
          <Route path="/inventory" element={<Inventory />} />
          <Route path="/sales" element={<Sales />} />
          <Route path="/customers" element={<Customers />} />
          <Route path="/suppliers" element={<Suppliers />} />
          <Route path="/expenses" element={<Expenses />} />
          <Route path="/reports" element={<Reports />} />
          <Route path="/settings" element={<Settings />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}

export default App
