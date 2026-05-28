/**
 * Professional Dashboard Page
 * Modern Compact Analytics Dashboard
 */

import { useEffect, useState, useCallback } from "react";
import { motion } from "framer-motion";
import {
  TrendingUp,
  Package,
  ShoppingCart,
  Zap,
  AlertCircle,
  CheckCircle2,
  Info,
} from "lucide-react";

import api from "../api";
import { Spinner } from "../components/ui";
import { useTheme } from "../contexts/ThemeContext";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line,
  CartesianGrid,
} from "recharts";

export default function Dashboard() {
  const { isDark } = useTheme();

  const [data, setData] = useState(null);
  const [filter, setFilter] = useState("all");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchDashboard = useCallback(async () => {
    try {
      setError(null);

      const res = await api.get(`dashboard/?filter=${filter}`);

      setData(res.data.data || res.data);
    } catch (err) {
      console.error(err);
      setError("Failed to load dashboard data");
    } finally {
      setLoading(false);
    }
  }, [filter]);

  useEffect(() => {
    setLoading(true);
    fetchDashboard();
  }, [fetchDashboard]);

  // WebSocket
  useEffect(() => {
    let ws = null;

    try {
      ws = new WebSocket("ws://127.0.0.1:8000/ws/dashboard/");

      ws.onmessage = (event) => {
        try {
          const live = JSON.parse(event.data);
          setData(live);
        } catch (err) {
          console.error(err);
        }
      };
    } catch (err) {
      console.warn("WebSocket Failed");
    }

    return () => {
      if (ws) ws.close();
    };
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-screen bg-gray-50 dark:bg-gray-950">
        <Spinner size="lg" color="emerald" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4">
        <div className="rounded-xl border border-red-200 dark:border-red-800 bg-red-50 dark:bg-red-900/20 p-4 text-red-600 dark:text-red-400">
          {error}
        </div>
      </div>
    );
  }

  const COLORS = [
    "#10b981",
    "#0ea5e9",
    "#f59e0b",
    "#ef4444",
    "#8b5cf6",
    "#ec4899",
  ];

  const filterOptions = ["all", "day", "week", "month", "year"];

  const KPICards = [
    {
      label: "Total Sales",
      value: data?.kpi?.total_sales,
      icon: ShoppingCart,
      trend: "+12%",
    },
    {
      label: "Average Sale",
      value: data?.kpi?.avg_sales,
      icon: TrendingUp,
      trend: "+8%",
    },
    {
      label: "Total Orders",
      value: data?.kpi?.total_orders,
      icon: Package,
      trend: "+15%",
    },
    {
      label: "Forecast",
      value: data?.forecast?.[0]?.forecasted_sales,
      icon: Zap,
      trend: "+23%",
    },
  ];

  return (
    <div className="min-h-full bg-gray-50 dark:bg-gray-950 transition-all duration-300">
      {/* Header */}
      <div className="sticky top-0 z-10 border-b border-gray-200 dark:border-gray-800 bg-white/90 dark:bg-gray-900/90 backdrop-blur-md">
        <div className="max-w-7xl mx-auto px-4 lg:px-6 py-3">
          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
            <div>
              <h1 className="text-xl font-bold text-gray-900 dark:text-white">
                Analytics Dashboard
              </h1>

              <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                Real-time sales analytics and business insights
              </p>
            </div>

            {/* Filters */}
            <div className="flex gap-2 flex-wrap">
              {filterOptions.map((option) => (
                <motion.button
                  key={option}
                  whileHover={{ scale: 1.03 }}
                  whileTap={{ scale: 0.95 }}
                  onClick={() => setFilter(option)}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition-all duration-300 ${
                    filter === option
                      ? "bg-emerald-600 text-white shadow-lg shadow-emerald-500/20"
                      : "bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700"
                  }`}
                >
                  {option.toUpperCase()}
                </motion.button>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-7xl mx-auto px-4 lg:px-6 py-5 space-y-5">
        {/* KPI CARDS */}
        <motion.div
          className="grid grid-cols-2 lg:grid-cols-4 gap-3"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
        >
          {KPICards.map((kpi, idx) => {
            const Icon = kpi.icon;

            return (
              <motion.div
                key={idx}
                whileHover={{ y: -3 }}
                transition={{ duration: 0.2 }}
                className="group"
              >
                <div className="relative overflow-hidden rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm hover:shadow-xl hover:shadow-emerald-500/10 transition-all duration-300">
                  {/* Glow */}
                  <div className="absolute inset-0 bg-gradient-to-br from-emerald-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />

                  <div className="relative z-10 flex items-start justify-between">
                    <div className="flex-1 min-w-0">
                      <p className="text-[11px] uppercase tracking-wide text-gray-500 dark:text-gray-400 font-semibold truncate">
                        {kpi.label}
                      </p>

                      <h3 className="mt-2 text-xl lg:text-2xl font-bold text-gray-900 dark:text-white">
                        {typeof kpi.value === "number"
                          ? kpi.value.toLocaleString()
                          : "0"}
                      </h3>

                      <div className="mt-3 flex items-center gap-2">
                        <span className="rounded-full bg-emerald-100 dark:bg-emerald-500/10 px-2 py-0.5 text-[10px] font-semibold text-emerald-700 dark:text-emerald-400">
                          {kpi.trend}
                        </span>

                        <span className="text-[10px] text-gray-500 dark:text-gray-400">
                          monthly
                        </span>
                      </div>
                    </div>

                    <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-gradient-to-br from-emerald-500 to-emerald-600 shadow-lg shadow-emerald-500/20">
                      <Icon className="h-5 w-5 text-white" />
                    </div>
                  </div>

                  {/* Progress */}
                  <div className="mt-4 h-1.5 overflow-hidden rounded-full bg-gray-100 dark:bg-gray-800">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{ width: `${65 + idx * 8}%` }}
                      transition={{ duration: 1 }}
                      className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-emerald-400"
                    />
                  </div>
                </div>
              </motion.div>
            );
          })}
        </motion.div>

        {/* CHARTS */}
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-4">
          {/* Top Products */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm hover:shadow-xl transition-all duration-300"
          >
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-sm font-bold text-gray-900 dark:text-white">
                Top Products
              </h3>

              <span className="text-xs text-emerald-600 font-semibold">
                Live
              </span>
            </div>

            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <BarChart data={data?.top_products || []}>
                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke={isDark ? "#374151" : "#e5e7eb"}
                  />

                  <XAxis
                    dataKey="product_name"
                    stroke={isDark ? "#9ca3af" : "#6b7280"}
                    fontSize={11}
                  />

                  <YAxis
                    stroke={isDark ? "#9ca3af" : "#6b7280"}
                    fontSize={11}
                  />

                  <Tooltip />

                  <Bar
                    dataKey="total_sales"
                    fill="#10b981"
                    radius={[8, 8, 0, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </motion.div>

          {/* Category Distribution */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm hover:shadow-xl transition-all duration-300"
          >
            <h3 className="text-sm font-bold text-gray-900 dark:text-white mb-4">
              Category Distribution
            </h3>

            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={data?.category_sales || []}
                    dataKey="total_sales"
                    nameKey="category"
                    outerRadius={85}
                  >
                    {(data?.category_sales || []).map((_, i) => (
                      <Cell key={i} fill={COLORS[i % COLORS.length]} />
                    ))}
                  </Pie>

                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
          </motion.div>
        </div>

        {/* BOTTOM SECTION */}
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-4">
          {/* Monthly Trend */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm hover:shadow-xl transition-all duration-300"
          >
            <h3 className="text-sm font-bold text-gray-900 dark:text-white mb-4">
              Monthly Sales
            </h3>

            <div className="h-64">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={data?.monthly_sales || []}>
                  <CartesianGrid
                    strokeDasharray="3 3"
                    stroke={isDark ? "#374151" : "#e5e7eb"}
                  />

                  <XAxis
                    dataKey="month"
                    stroke={isDark ? "#9ca3af" : "#6b7280"}
                    fontSize={11}
                  />

                  <YAxis
                    stroke={isDark ? "#9ca3af" : "#6b7280"}
                    fontSize={11}
                  />

                  <Tooltip />

                  <Line
                    type="monotone"
                    dataKey="total_sales"
                    stroke="#10b981"
                    strokeWidth={3}
                    dot={{ r: 4 }}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </motion.div>

          {/* Regional Performance */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm hover:shadow-xl transition-all duration-300"
          >
            <h3 className="text-sm font-bold text-gray-900 dark:text-white mb-4">
              Regional Performance
            </h3>

            <div className="space-y-4">
              {(data?.region_sales || []).slice(0, 6).map((region, idx) => (
                <div key={idx}>
                  <div className="flex justify-between mb-1">
                    <span className="text-xs font-medium text-gray-700 dark:text-gray-300">
                      {region.region}
                    </span>

                    <span className="text-xs font-bold text-emerald-600">
                      ${region.total_sales?.toLocaleString()}
                    </span>
                  </div>

                  <div className="h-2 rounded-full overflow-hidden bg-gray-100 dark:bg-gray-800">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{
                        width: `${
                          (region.total_sales / (data?.kpi?.total_sales || 1)) *
                          100
                        }%`,
                      }}
                      transition={{ duration: 1 }}
                      className="h-full rounded-full bg-gradient-to-r from-emerald-500 to-emerald-400"
                    />
                  </div>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* AI Insights */}
        {data?.insights?.length > 0 && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="rounded-2xl border border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 p-4 shadow-sm"
          >
            <h3 className="text-sm font-bold text-gray-900 dark:text-white mb-4">
              AI Insights
            </h3>

            <div className="space-y-3">
              {data.insights.map((insight, idx) => (
                <motion.div
                  key={idx}
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  transition={{ delay: idx * 0.1 }}
                  className="flex gap-3 rounded-xl bg-gray-50 dark:bg-gray-800 p-3"
                >
                  <div className="mt-0.5">
                    {insight.severity === "positive" && (
                      <CheckCircle2 className="w-5 h-5 text-emerald-500" />
                    )}

                    {insight.severity === "warning" && (
                      <AlertCircle className="w-5 h-5 text-orange-500" />
                    )}

                    {insight.severity === "info" && (
                      <Info className="w-5 h-5 text-blue-500" />
                    )}
                  </div>

                  <div>
                    <p className="text-sm font-semibold text-gray-900 dark:text-white">
                      {insight.type}
                    </p>

                    <p className="text-xs text-gray-600 dark:text-gray-400 mt-1">
                      {insight.message}
                    </p>
                  </div>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}
      </div>
    </div>
  );
}
