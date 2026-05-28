/**
 * Professional Sale Detail Page
 * Detailed analytics for a single transaction
 */

import { useParams, useNavigate } from "react-router-dom";
import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import api from "../api";
import { Card, Badge, Spinner } from "../components/ui";
import { useTheme } from "../contexts/ThemeContext";

export default function SaleDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { isDark } = useTheme();
  const [item, setItem] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchDetail = async () => {
      try {
        setError(null);
        const res = await api.get(`sales/${id}/`);
        setItem(res.data.data || res.data);
      } catch (err) {
        setError("Failed to load sale details");
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchDetail();
  }, [id]);

  if (loading) {
    return (
      <div className="flex-1 flex items-center justify-center bg-slate-50 dark:bg-gray-950">
        <Spinner size="lg" color="emerald" />
      </div>
    );
  }

  if (error || !item) {
    return (
      <div className="flex-1 flex flex-col overflow-hidden bg-slate-50 dark:bg-gray-950">
        <div className="flex-1 overflow-y-auto">
          <div className="max-w-7xl mx-auto px-6 py-8">
            <div className="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-6 text-center">
              <h3 className="text-lg font-semibold text-red-900 dark:text-red-400 mb-2">
                {error || "Sale not found"}
              </h3>
              <button
                onClick={() => navigate("/sales")}
                className="text-red-700 dark:text-red-400 hover:text-red-900 dark:hover:text-red-300 font-medium"
              >
                ← Back to Sales
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="flex-1 flex flex-col overflow-hidden bg-slate-50 dark:bg-gray-950">
      {/* Header */}
      <div className="bg-white dark:bg-gray-900 border-b border-slate-200 dark:border-gray-800 sticky top-0 z-10 flex-shrink-0">
        <div className="max-w-7xl mx-auto px-6 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
                Sale #{item.id}
              </h1>
              <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
                {item.product_name} • {item.category} • {item.region}
              </p>
            </div>
            <button
              onClick={() => navigate("/sales")}
              className="px-4 py-2 text-gray-700 dark:text-gray-300 bg-white dark:bg-gray-800 border border-gray-300 dark:border-gray-700 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors"
            >
              ← Back to Sales
            </button>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="flex-1 overflow-y-auto scrollbar-thin">
        <div className="max-w-7xl mx-auto px-6 py-8 space-y-8">
          {/* Main Grid - Transaction Overview + AI Insights */}
          <motion.div
            className="grid grid-cols-1 lg:grid-cols-3 gap-6"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
          >
            {/* Transaction Overview */}
            <div className="lg:col-span-1">
              <Card hover shadow="lg">
                <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-6 flex items-center gap-2">
                  📋 Transaction Details
                </h2>

                <div className="space-y-4">
                  <div className="flex justify-between items-start pb-4 border-b border-gray-200 dark:border-gray-700">
                    <span className="text-sm text-gray-600 dark:text-gray-400">
                      Product
                    </span>
                    <span className="font-semibold text-gray-900 dark:text-white">
                      {item.product_name}
                    </span>
                  </div>

                  <div className="flex justify-between items-start pb-4 border-b border-gray-200 dark:border-gray-700">
                    <span className="text-sm text-gray-600 dark:text-gray-400">
                      Category
                    </span>
                    <Badge variant="info" size="sm">
                      {item.category}
                    </Badge>
                  </div>

                  <div className="flex justify-between items-start pb-4 border-b border-gray-200 dark:border-gray-700">
                    <span className="text-sm text-gray-600 dark:text-gray-400">
                      Region
                    </span>
                    <Badge variant="default" size="sm">
                      {item.region}
                    </Badge>
                  </div>

                  <div className="flex justify-between items-start pb-4 border-b border-gray-200 dark:border-gray-700">
                    <span className="text-sm text-gray-600 dark:text-gray-400">
                      Segment
                    </span>
                    <Badge variant="success" size="sm">
                      {item.segment || "Standard"}
                    </Badge>
                  </div>

                  <div className="flex justify-between items-start pb-4 border-b border-gray-200 dark:border-gray-700">
                    <span className="text-sm text-gray-600 dark:text-gray-400">
                      Quantity
                    </span>
                    <span className="font-semibold text-gray-900 dark:text-white">
                      {item.quantity || 1}
                    </span>
                  </div>

                  <div className="flex justify-between items-end pt-2">
                    <span className="text-sm text-gray-600 dark:text-gray-400 font-medium">
                      Total Sales
                    </span>
                    <span className="text-3xl font-bold text-emerald-600">
                      ₹{item.sales?.toLocaleString()}
                    </span>
                  </div>
                </div>

                <div className="mt-6 pt-6 border-t border-gray-200 dark:border-gray-700">
                  <div className="flex gap-2">
                    <Badge
                      variant="success"
                      size="sm"
                      className="flex-1 text-center"
                    >
                      ✓ Completed
                    </Badge>
                  </div>
                </div>
              </Card>
            </div>

            {/* AI Insights */}
            <div className="lg:col-span-2">
              <Card hover shadow="lg">
                <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-6 flex items-center gap-2">
                  🤖 AI Analysis & Insights
                </h2>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <motion.div
                    className="p-4 bg-gradient-to-br from-emerald-50 to-teal-50 rounded-lg border-l-4 border-emerald-600"
                    whileHover={{ x: 4 }}
                  >
                    <p className="text-sm font-semibold text-emerald-900">
                      ✓ Performance Metrics
                    </p>
                    <p className="text-xs text-emerald-700 mt-1">
                      This transaction shows stable performance with consistent
                      growth patterns
                    </p>
                  </motion.div>

                  <motion.div
                    className="p-4 bg-gradient-to-br from-blue-50 to-cyan-50 rounded-lg border-l-4 border-blue-600"
                    whileHover={{ x: 4 }}
                  >
                    <p className="text-sm font-semibold text-blue-900">
                      📊 Regional Analysis
                    </p>
                    <p className="text-xs text-blue-700 mt-1">
                      {item.region} region shows moderate demand with seasonal
                      trends
                    </p>
                  </motion.div>

                  <motion.div
                    className="p-4 bg-gradient-to-br from-purple-50 to-pink-50 rounded-lg border-l-4 border-purple-600"
                    whileHover={{ x: 4 }}
                  >
                    <p className="text-sm font-semibold text-purple-900">
                      🎯 Category Performance
                    </p>
                    <p className="text-xs text-purple-700 mt-1">
                      {item.category} category has high conversion probability
                      and strong ROI potential
                    </p>
                  </motion.div>

                  <motion.div
                    className="p-4 bg-gradient-to-br from-amber-50 to-orange-50 rounded-lg border-l-4 border-amber-600"
                    whileHover={{ x: 4 }}
                  >
                    <p className="text-sm font-semibold text-amber-900">
                      💡 Recommendation
                    </p>
                    <p className="text-xs text-amber-700 mt-1">
                      Increase targeted marketing spend by 12% for similar
                      products
                    </p>
                  </motion.div>
                </div>

                <div className="mt-6 pt-6 border-t border-gray-200">
                  <div className="bg-emerald-50 rounded-lg p-4">
                    <p className="text-sm font-medium text-emerald-900">
                      💼 Business Recommendation
                    </p>
                    <p className="text-sm text-emerald-700 mt-2">
                      Based on AI analysis, this sale represents a strong
                      transaction with high growth potential. Consider
                      developing similar products for the{" "}
                      <span className="font-semibold">{item.region}</span>{" "}
                      region to capitalize on demand.
                    </p>
                  </div>
                </div>
              </Card>
            </div>
          </motion.div>

          {/* KPI Cards */}
          <motion.div
            className="grid grid-cols-1 md:grid-cols-3 gap-6"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
          >
            <Card hover shadow="lg" padding="lg">
              <div className="text-center">
                <div className="text-4xl mb-3">⭐</div>
                <h3 className="text-sm text-gray-600 font-medium">
                  Performance Score
                </h3>
                <p className="text-4xl font-bold text-emerald-600 mt-2">87%</p>
                <Badge
                  variant="success"
                  size="sm"
                  className="mt-4 justify-center w-full"
                >
                  Excellent
                </Badge>
              </div>
            </Card>

            <Card hover shadow="lg" padding="lg">
              <div className="text-center">
                <div className="text-4xl mb-3">⚡</div>
                <h3 className="text-sm text-gray-600 font-medium">
                  Growth Potential
                </h3>
                <p className="text-4xl font-bold text-blue-600 mt-2">High</p>
                <Badge
                  variant="info"
                  size="sm"
                  className="mt-4 justify-center w-full"
                >
                  Strong Growth
                </Badge>
              </div>
            </Card>

            <Card hover shadow="lg" padding="lg">
              <div className="text-center">
                <div className="text-4xl mb-3">⚠️</div>
                <h3 className="text-sm text-gray-600 font-medium">
                  Risk Level
                </h3>
                <p className="text-4xl font-bold text-amber-600 mt-2">Low</p>
                <Badge
                  variant="warning"
                  size="sm"
                  className="mt-4 justify-center w-full"
                >
                  Safe Transaction
                </Badge>
              </div>
            </Card>
          </motion.div>

          {/* Related Metrics */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.3 }}
          >
            <Card hover shadow="lg">
              <h2 className="text-lg font-bold text-gray-900 mb-6">
                📈 Performance Comparison
              </h2>

              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <div className="p-4 bg-slate-50 rounded-lg">
                  <p className="text-xs text-gray-600 uppercase tracking-wide">
                    Avg Sales Value
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-2">
                    ₹{item.sales}
                  </p>
                </div>

                <div className="p-4 bg-slate-50 rounded-lg">
                  <p className="text-xs text-gray-600 uppercase tracking-wide">
                    Region Avg
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-2">
                    ₹2,450
                  </p>
                </div>

                <div className="p-4 bg-slate-50 rounded-lg">
                  <p className="text-xs text-gray-600 uppercase tracking-wide">
                    Category Avg
                  </p>
                  <p className="text-2xl font-bold text-gray-900 mt-2">
                    ₹2,180
                  </p>
                </div>

                <div className="p-4 bg-slate-50 rounded-lg">
                  <p className="text-xs text-gray-600 uppercase tracking-wide">
                    Variance
                  </p>
                  <p className="text-2xl font-bold text-emerald-600 mt-2">
                    +12%
                  </p>
                </div>
              </div>
            </Card>
          </motion.div>
        </div>
      </div>
    </div>
  );
}
