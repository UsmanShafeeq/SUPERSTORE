/**
 * Reusable Alert Component
 */

export default function Alert({
  children,
  type = "info",
  closeable = true,
  onClose = () => {},
  className = "",
}) {
  const types = {
    success: {
      bg: "bg-green-50",
      border: "border-green-200",
      text: "text-green-800",
      icon: "✓",
    },
    error: {
      bg: "bg-red-50",
      border: "border-red-200",
      text: "text-red-800",
      icon: "✕",
    },
    warning: {
      bg: "bg-yellow-50",
      border: "border-yellow-200",
      text: "text-yellow-800",
      icon: "!",
    },
    info: {
      bg: "bg-blue-50",
      border: "border-blue-200",
      text: "text-blue-800",
      icon: "i",
    },
  };

  const style = types[type];

  return (
    <div
      className={`
        ${style.bg} ${style.border} ${style.text}
        border rounded-lg p-4 flex items-start gap-3
        ${className}
      `}
    >
      <span className="text-lg font-bold mt-0.5">{style.icon}</span>
      <div className="flex-1">{children}</div>
      {closeable && (
        <button
          onClick={onClose}
          className="text-lg font-bold opacity-70 hover:opacity-100 transition-opacity"
        >
          ×
        </button>
      )}
    </div>
  );
}
