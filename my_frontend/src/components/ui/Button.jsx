/**
 * Reusable Button Component
 * Professional, accessible button with multiple variants
 */

export default function Button({
  children,
  variant = "primary",
  size = "md",
  className = "",
  disabled = false,
  loading = false,
  icon: Icon = null,
  onClick = () => {},
  ...props
}) {
  const baseStyles =
    "font-medium transition-all duration-200 inline-flex items-center gap-2 rounded-lg focus:outline-none focus:ring-2 focus:ring-offset-2 cursor-pointer";

  const variants = {
    primary:
      "bg-emerald-600 text-white hover:bg-emerald-700 focus:ring-emerald-500 active:scale-95 shadow-md hover:shadow-lg",
    secondary:
      "bg-white text-emerald-600 border-2 border-emerald-600 hover:bg-emerald-50 focus:ring-emerald-500",
    ghost: "text-emerald-600 hover:bg-emerald-50 focus:ring-emerald-500",
    danger: "bg-red-600 text-white hover:bg-red-700 focus:ring-red-500",
    success:
      "bg-emerald-600 text-white hover:bg-emerald-700 focus:ring-emerald-500",
  };

  const sizes = {
    sm: "px-3 py-1.5 text-sm",
    md: "px-4 py-2 text-base",
    lg: "px-6 py-3 text-lg",
    xl: "px-8 py-4 text-xl",
  };

  return (
    <button
      className={`${baseStyles} ${variants[variant]} ${sizes[size]} ${disabled ? "opacity-50 cursor-not-allowed" : ""} ${className}`}
      disabled={disabled || loading}
      onClick={onClick}
      {...props}
    >
      {Icon && <Icon size={size === "sm" ? 16 : size === "md" ? 20 : 24} />}
      {loading ? (
        <>
          <span className="inline-block animate-spin">⚙️</span>
          {children}
        </>
      ) : (
        children
      )}
    </button>
  );
}
