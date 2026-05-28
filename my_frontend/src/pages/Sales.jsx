/**
 * Professional Sales Dashboard (Fixed + Clean)
 */

import { useEffect, useState, useCallback, useMemo } from "react";
import { Link } from "react-router-dom";
import { motion } from "framer-motion";
import api from "../api";
import { Card, Input, Button, Badge, Spinner } from "../components/ui";
import { useTheme } from "../contexts/ThemeContext";

export default function Sales() {
  const { isDark } = useTheme();

  const [data, setData] = useState([]);
  const [page, setPage] = useState(1);
  const [count, setCount] = useState(0);
  const [search, setSearch] = useState("");
  const [sort, setSort] = useState("-id");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const pageSize = 20;

  // ---------------- FETCH DATA ----------------
  const fetchData = useCallback(async () => {
    setLoading(true);

    try {
      setError(null);

      const res = await api.get(
        `sales/?page=${page}&page_size=${pageSize}&search=${search}&ordering=${sort}`,
      );

      const cleaned = (res.data.results || res.data.data || res.data || []).map(
        (item) => ({
          ...item,
          sales: Number(item.sales) || 0, // 🔥 FIX HERE
        }),
      );

      setData(cleaned);
      setCount(res.data.count || 0);
    } catch (err) {
      setError("Failed to load sales data");
    } finally {
      setLoading(false);
    }
  }, [page, search, sort]);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  useEffect(() => {
    const t = setTimeout(() => setPage(1), 300);
    return () => clearTimeout(t);
  }, [search]);

  // ---------------- SAFE ANALYTICS ----------------
  const analytics = useMemo(() => {
    if (!data.length) {
      return { total: 0, avg: 0, max: 0 };
    }

    const validSales = data
      .map((i) => Number(i.sales) || 0)
      .filter((n) => !isNaN(n));

    const total = validSales.reduce((a, b) => a + b, 0);
    const avg = validSales.length ? total / validSales.length : 0;
    const max = validSales.length ? Math.max(...validSales) : 0;

    return {
      total: Number(total.toFixed(2)),
      avg: Number(avg.toFixed(2)),
      max: Number(max.toFixed(2)),
    };
  }, [data]);

  const totalPages = Math.ceil(count / pageSize);

  const toggleSort = (field) => {
    setSort((prev) => (prev === field ? `-${field}` : field));
  };

  const SortIcon = ({ field }) => (
    <span className="ml-1 text-xs opacity-60">
      {sort === field ? "↑" : sort === `-${field}` ? "↓" : "↕"}
    </span>
  );

  // ---------------- LOADING ----------------
  if (loading && data.length === 0) {
    return (
      <div className="flex items-center justify-center h-screen bg-white dark:bg-gray-950">
        <Spinner size="lg" color="emerald" />
      </div>
    );
  }

  return (
    <div className="flex flex-col flex-1 overflow-hidden bg-gray-50 dark:bg-gray-950">
      {/* HEADER */}
      <div className="sticky top-0 z-10 bg-white/90 dark:bg-gray-900/90 backdrop-blur border-b">
        <div className="max-w-7xl mx-auto px-6 py-3">
          <h1 className="text-xl font-semibold">Sales Dashboard</h1>
          <p className="text-xs text-gray-500">Manage sales data efficiently</p>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto">
        <div className="max-w-7xl mx-auto px-6 py-6">
          {/* ANALYTICS (FIXED OUTPUT) */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3 mb-4">
            <Card padding="md">
              <p className="text-xs text-gray-500">Total Sales</p>
              <h2 className="text-lg font-bold text-emerald-600">
                ₹{analytics.total.toLocaleString()}
              </h2>
            </Card>

            <Card padding="md">
              <p className="text-xs text-gray-500">Average Sales</p>
              <h2 className="text-lg font-bold">
                ₹{analytics.avg.toLocaleString()}
              </h2>
            </Card>

            <Card padding="md">
              <p className="text-xs text-gray-500">Highest Sale</p>
              <h2 className="text-lg font-bold text-emerald-600">
                ₹{analytics.max.toLocaleString()}
              </h2>
            </Card>
          </div>

          {/* FILTERS */}
          <Card padding="md" className="mb-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              <Input
                placeholder="Search..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
              />

              <select
                value={sort}
                onChange={(e) => setSort(e.target.value)}
                className="w-full px-3 py-2 text-sm border rounded-lg dark:bg-gray-800"
              >
                <option value="-id">Newest</option>
                <option value="id">Oldest</option>
                <option value="-sales">High Sales</option>
                <option value="sales">Low Sales</option>
              </select>

              <div className="flex gap-2">
                <Button
                  className="text-xs px-2 py-1 w-full"
                  onClick={fetchData}
                >
                  Refresh
                </Button>
              </div>
            </div>
          </Card>

          {/* TABLE */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-xl border bg-white dark:bg-gray-900 overflow-hidden"
          >
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="bg-gray-100 dark:bg-gray-800 text-xs">
                  <tr>
                    <th className="px-4 py-3">ID</th>
                    <th className="px-4 py-3">Product</th>
                    <th className="px-4 py-3">Category</th>
                    <th className="px-4 py-3">Region</th>
                    <th className="px-4 py-3">Sales</th>
                    <th className="px-4 py-3">Action</th>
                  </tr>
                </thead>

                <tbody>
                  {data.length > 0 ? (
                    data.map((item) => (
                      <tr
                        key={item.id}
                        className="border-t hover:bg-gray-50 dark:hover:bg-gray-800"
                      >
                        <td className="px-4 py-2">#{item.id}</td>
                        <td className="px-4 py-2">{item.product_name}</td>

                        <td className="px-4 py-2">
                          <Badge size="sm">{item.category}</Badge>
                        </td>

                        <td className="px-4 py-2">
                          <Badge size="sm">{item.region}</Badge>
                        </td>

                        <td className="px-4 py-2 font-semibold text-emerald-600">
                          ₹{Number(item.sales || 0).toLocaleString()}
                        </td>

                        <td className="px-4 py-2">
                          <Link
                            to={`/sales/${item.id}`}
                            className="px-2 py-1 text-xs bg-emerald-600 text-white rounded"
                          >
                            View
                          </Link>
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan="6" className="text-center py-10 text-sm">
                        No data found
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
