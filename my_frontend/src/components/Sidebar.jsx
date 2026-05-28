import { Link, useLocation } from "react-router-dom";
import { useState } from "react";
import {
  LayoutDashboard,
  TrendingUp,
  MessageSquare,
  Settings,
  ChevronLeft,
  ChevronRight,
  BarChart3,
  Users,
  Package,
  FileText,
} from "lucide-react";
import { motion } from "framer-motion";
import { useTheme } from "../contexts/ThemeContext";

function Sidebar() {
  const location = useLocation();
  const [isCollapsed, setIsCollapsed] = useState(false);
  const { isDark } = useTheme();

  const navItems = [
    { label: "Dashboard", path: "/", icon: LayoutDashboard },
    { label: "Sales", path: "/sales", icon: TrendingUp },
    { label: "Analytics", path: "/analytics", icon: BarChart3 },
    { label: "Customers", path: "/customers", icon: Users },
    { label: "Products", path: "/products", icon: Package },
    { label: "Reports", path: "/reports", icon: FileText },
    { label: "AI Assistant", path: "/chatbot", icon: MessageSquare },
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <motion.aside
      animate={{ width: isCollapsed ? 80 : 280 }}
      transition={{ duration: 0.3 }}
      className="bg-gradient-to-b from-emerald-700 via-emerald-800 to-emerald-950 text-white flex flex-col h-screen shadow-2xl border-r border-emerald-600/30 relative overflow-hidden"
    >
      {/* Animated Background */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-0 left-0 w-40 h-40 bg-emerald-600/10 rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2"></div>
        <div className="absolute bottom-0 right-0 w-40 h-40 bg-emerald-600/10 rounded-full blur-3xl translate-x-1/2 translate-y-1/2"></div>
      </div>

      {/* Logo Section */}
      <div className="relative p-6 border-b border-emerald-600/20 backdrop-blur-sm">
        <div className="flex items-center justify-between">
          {!isCollapsed && (
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
            >
              <h1 className="text-2xl font-bold tracking-wider bg-gradient-to-r from-white to-emerald-100 bg-clip-text text-transparent">
                NOVA
              </h1>
              <p className="text-emerald-200 text-xs mt-1 font-medium">
                AI Intelligence
              </p>
            </motion.div>
          )}
          <motion.button
            whileHover={{ scale: 1.1 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => setIsCollapsed(!isCollapsed)}
            className="p-1.5 hover:bg-emerald-600/50 rounded-lg transition-colors"
          >
            {isCollapsed ? (
              <ChevronRight className="w-5 h-5" />
            ) : (
              <ChevronLeft className="w-5 h-5" />
            )}
          </motion.button>
        </div>
      </div>

      {/* Navigation Menu */}
      <nav className="relative flex-1 p-4 space-y-2 overflow-y-auto scrollbar-thin">
        {navItems.map((item, index) => {
          const Icon = item.icon;
          const active = isActive(item.path);

          return (
            <motion.div
              key={item.path}
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: index * 0.05 }}
            >
              <Link
                to={item.path}
                className={`
                  flex items-center gap-3 px-4 py-3 rounded-lg transition-all duration-200 relative group
                  ${
                    active
                      ? "bg-emerald-500/80 text-white shadow-lg shadow-emerald-500/20 border border-emerald-400/50"
                      : "text-emerald-100 hover:bg-emerald-600/40 border border-transparent hover:border-emerald-500/20"
                  }
                `}
              >
                {/* Active indicator */}
                {active && (
                  <motion.div
                    layoutId="activeIndicator"
                    className="absolute left-0 top-0 bottom-0 w-1 bg-white rounded-r"
                  />
                )}

                <Icon className="w-5 h-5 flex-shrink-0" />

                {!isCollapsed && (
                  <span className="text-sm font-medium whitespace-nowrap">
                    {item.label}
                  </span>
                )}

                {!isCollapsed && active && (
                  <motion.div
                    className="ml-auto"
                    animate={{ x: [0, 3, 0] }}
                    transition={{ duration: 2, repeat: Infinity }}
                  >
                    <ChevronRight className="w-4 h-4" />
                  </motion.div>
                )}
              </Link>
            </motion.div>
          );
        })}
      </nav>

      {/* Settings and Footer */}
      <div className="relative p-4 border-t border-emerald-600/20 backdrop-blur-sm space-y-2">
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <Link
            to="/settings"
            className="flex items-center gap-3 px-4 py-3 rounded-lg text-emerald-100 hover:bg-emerald-600/40 transition-colors duration-200"
          >
            <Settings className="w-5 h-5 flex-shrink-0" />
            {!isCollapsed && (
              <span className="text-sm font-medium">Settings</span>
            )}
          </Link>
        </motion.div>

        {!isCollapsed && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="px-4 py-3 text-xs text-emerald-300 border-t border-emerald-600/20 pt-4"
          >
            <p className="font-semibold mb-1">Nova v1.0</p>
            <p>AI-Powered Dashboard</p>
          </motion.div>
        )}
      </div>
    </motion.aside>
  );
}

export default Sidebar;
