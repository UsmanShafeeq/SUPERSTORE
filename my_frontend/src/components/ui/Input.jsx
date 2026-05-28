/**
 * Reusable Input Component
 * Professional text input with validation states
 */

export default function Input({
  type = "text",
  placeholder = "",
  value = "",
  onChange = () => {},
  onFocus = () => {},
  onBlur = () => {},
  disabled = false,
  error = false,
  helperText = "",
  label = "",
  icon: Icon = null,
  className = "",
  ...props
}) {
  return (
    <div className="w-full">
      {label && (
        <label className="block text-sm font-medium text-gray-700 mb-2">
          {label}
        </label>
      )}
      <div className="relative">
        {Icon && (
          <div className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400">
            <Icon size={20} />
          </div>
        )}
        <input
          type={type}
          placeholder={placeholder}
          value={value}
          onChange={onChange}
          onFocus={onFocus}
          onBlur={onBlur}
          disabled={disabled}
          className={`
            w-full
            px-4 py-2
            ${Icon ? "pl-10" : ""}
            border-2 rounded-lg
            transition-all duration-200
            focus:outline-none
            text-gray-900
            placeholder-gray-400
            ${error ? "border-red-500 focus:ring-red-500" : "border-gray-300 focus:border-emerald-500 focus:ring-2 focus:ring-emerald-100"}
            ${disabled ? "bg-gray-100 cursor-not-allowed opacity-50" : "bg-white"}
            ${className}
          `}
          {...props}
        />
      </div>
      {helperText && (
        <p
          className={`text-sm mt-1 ${error ? "text-red-500" : "text-gray-500"}`}
        >
          {helperText}
        </p>
      )}
    </div>
  );
}
