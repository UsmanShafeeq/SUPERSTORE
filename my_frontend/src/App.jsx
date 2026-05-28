import { Routes, Route } from "react-router-dom";
import { ThemeProvider } from "./contexts/ThemeContext";

import Sidebar from "./components/Sidebar";
import Navbar from "./components/Navbar";

import Dashboard from "./pages/Dashboard";
import Sales from "./pages/Sales";
import SaleDetail from "./pages/SaleDetail";
import ChatBot from "./pages/ChatBot";

function App() {
  return (
    <ThemeProvider>
      <div className="flex h-screen overflow-hidden bg-gray-100 dark:bg-gray-950">
        {/* Sidebar */}
        <Sidebar />

        {/* Main Layout */}
        <div className="flex flex-1 flex-col overflow-hidden">
          {/* Navbar */}
          <Navbar />

          {/* Scrollable Content */}
          <main className="flex-1 overflow-y-auto p-6 scrollbar-thin scrollbar-thumb-emerald-600 scrollbar-track-transparent">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/sales" element={<Sales />} />
              <Route path="/sales/:id" element={<SaleDetail />} />
              <Route path="/chatbot" element={<ChatBot />} />
            </Routes>
          </main>
        </div>
      </div>
    </ThemeProvider>
  );
}

export default App;
