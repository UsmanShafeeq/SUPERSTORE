import { motion } from "framer-motion";

export function SkeletonLoader({
  width = "100%",
  height = "20px",
  className = "",
}) {
  return (
    <motion.div
      className={`bg-gradient-to-r from-gray-200 via-gray-100 to-gray-200 dark:from-gray-800 dark:via-gray-700 dark:to-gray-800 rounded-lg animate-shimmer ${className}`}
      style={{ width, height }}
    />
  );
}

export function LoadingCard() {
  return (
    <div className="bg-white dark:bg-gray-900 rounded-2xl p-6 border border-gray-200 dark:border-gray-800 space-y-4">
      <SkeletonLoader height="20px" width="40%" />
      <SkeletonLoader height="32px" width="60%" />
      <div className="space-y-2">
        <SkeletonLoader height="12px" />
        <SkeletonLoader height="12px" width="80%" />
      </div>
    </div>
  );
}

export function LoadingGrid({ count = 4 }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {Array.from({ length: count }).map((_, i) => (
        <LoadingCard key={i} />
      ))}
    </div>
  );
}

export default SkeletonLoader;
