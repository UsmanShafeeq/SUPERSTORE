/**
 * Reusable Card Component
 * Flexible container with professional styling
 */

export default function Card({
  children,
  className = "",
  hover = true,
  padding = "md",
  border = true,
  shadow = "md",
  bg = "white",
  onClick = null,
}) {
  const paddingClasses = {
    sm: "p-3",
    md: "p-4",
    lg: "p-6",
    xl: "p-8",
  };

  const shadowClasses = {
    none: "",
    sm: "shadow-sm",
    md: "shadow-md",
    lg: "shadow-lg",
    xl: "shadow-xl",
  };

  return (
    <div
      className={`
        ${paddingClasses[padding]}
        ${shadowClasses[shadow]}
        ${border ? "border border-gray-200" : ""}
        ${bg === "white" ? "bg-white" : bg === "light" ? "bg-gray-50" : "bg-gradient-to-br from-emerald-50 to-white"}
        rounded-lg
        transition-all duration-200
        ${hover ? "hover:shadow-lg hover:border-emerald-300" : ""}
        ${onClick ? "cursor-pointer" : ""}
        ${className}
      `}
      onClick={onClick}
    >
      {children}
    </div>
  );
}
