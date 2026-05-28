# 🚀 Nova AI Sales Dashboard - Premium Edition

A modern, enterprise-grade AI-powered Sales Dashboard with ChatGPT-style chatbot interface, built with React, Vite, Tailwind CSS, and Framer Motion.

## ✨ Key Features

### 🎨 Design & UX

- **Professional Green & White Theme**: Modern SaaS-style color scheme with emerald green primary color
- **Dark/Light Mode**: Full theme support with localStorage persistence
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Smooth Animations**: Powered by Framer Motion for premium feel
- **Accessibility**: Semantic HTML, ARIA labels, and keyboard navigation

### 💬 ChatGPT-Style Chatbot

- **Dual-Panel Layout**: Chat history sidebar + main chat area
- **Message Features**:
  - Green user message bubbles with right alignment
  - White AI message bubbles with left alignment
  - Timestamps for all messages
  - Copy button on hover
  - Regenerate response option for AI messages
- **Chat History**: Collapsible sidebar with conversation search and delete
- **Typing Animation**: Smooth animated typing indicator
- **Suggested Questions**: Quick-start prompts on new conversations
- **Backend Integration**: Ready for Django REST API and WebSocket connections

### 📊 Dashboard

- **KPI Cards**: Real-time metrics with trend indicators
  - Total Sales
  - Average Sale Value
  - Total Orders
  - Growth Forecast
- **Data Visualizations**:
  - Bar Chart: Top Products
  - Pie Chart: Category Distribution
  - Line Chart: Monthly Sales Trend
  - Progress Bars: Regional Performance
- **AI Insights**: Automated analysis with severity indicators
- **Live Updates**: WebSocket integration for real-time data
- **Filter Options**: View data by day, week, month, year

### 🏪 Sales Module

- **Data Table**: Sortable, searchable sales records
- **Pagination**: 20 records per page with navigation
- **Advanced Filtering**: Search, sort, and filter capabilities
- **Detail Page**: Comprehensive transaction analytics
- **Export Options**: PDF, CSV, Excel (ready for implementation)

### 🎯 Navigation

- **Collapsible Sidebar**: 7+ navigation items with icons
  - Dashboard
  - Sales
  - Analytics
  - Customers
  - Products
  - Reports
  - AI Assistant
  - Settings
- **Professional Navbar**:
  - Search functionality
  - Notifications dropdown
  - Profile menu
  - Dark/light theme toggle
- **Active State Highlighting**: Visual feedback for current page

## 🛠️ Technology Stack

### Frontend

- **React 19**: Latest React features and hooks
- **Vite**: Lightning-fast build tool
- **Tailwind CSS 4**: Utility-first CSS framework
- **Framer Motion**: Animation library
- **Lucide React**: Premium icon library
- **Zustand**: Lightweight state management
- **Recharts**: Data visualization library
- **Axios**: HTTP client
- **React Router**: Client-side routing

### Backend Integration Ready

- **Django REST Framework**: API endpoints
- **WebSocket**: Real-time data updates
- **Token Authentication**: Secure API access

## 📁 Project Structure

```
my_frontend/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx          # Professional header
│   │   ├── Sidebar.jsx         # Collapsible navigation
│   │   ├── SkeletonLoader.jsx  # Loading states
│   │   ├── ErrorBoundary.jsx   # Error handling
│   │   └── ui/
│   │       ├── Alert.jsx
│   │       ├── Badge.jsx
│   │       ├── Button.jsx
│   │       ├── Card.jsx
│   │       ├── Input.jsx
│   │       └── Spinner.jsx
│   ├── contexts/
│   │   └── ThemeContext.jsx    # Dark/light mode
│   ├── stores/
│   │   └── chatStore.js        # Chat state (Zustand)
│   ├── pages/
│   │   ├── Dashboard.jsx       # Analytics dashboard
│   │   ├── Sales.jsx           # Sales data table
│   │   ├── SaleDetail.jsx      # Transaction details
│   │   └── ChatBot.jsx         # ChatGPT-style chat
│   ├── App.jsx                 # Main app component
│   ├── App.css                 # Global styles
│   ├── index.css               # Tailwind directives
│   └── main.jsx                # Entry point
├── tailwind.config.js          # Tailwind configuration
├── vite.config.js              # Vite configuration
├── package.json                # Dependencies
└── index.html                  # HTML template
```

## 🎨 Color Palette

### Primary Colors

- **Emerald Green**: `#10b981` - Main brand color
- **Dark Green**: `#15803d` - Sidebar background
- **White**: `#ffffff` - Light backgrounds

### Secondary Colors

- **Light Gray**: `#f3f4f6` - Page backgrounds
- **Gray**: `#6b7280` - Text and borders
- **Dark Gray**: `#111827` - Dark mode backgrounds

### Status Colors

- **Success**: `#10b981` (emerald)
- **Warning**: `#f59e0b` (orange)
- **Error**: `#ef4444` (red)
- **Info**: `#0ea5e9` (blue)

## 🚀 Getting Started

### Prerequisites

- Node.js 16+ and npm 8+
- Python 3.8+ and Django backend

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Environment Configuration

Create `.env` file in project root:

```env
VITE_API_URL=http://localhost:8000/api
VITE_WS_URL=ws://localhost:8000/ws
```

## 💻 Development Workflow

### Code Style

- **ESLint**: Linting rules configured
- **Prettier**: Code formatting (if added)
- **Tailwind**: CSS utility classes only

### Components

All components follow these patterns:

```jsx
import { motion } from "framer-motion";
import { useTheme } from "../contexts/ThemeContext";

export function MyComponent() {
  const { isDark } = useTheme();

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className={`
        bg-white dark:bg-gray-900
        text-gray-900 dark:text-white
        transition-colors duration-300
      `}
    >
      {/* Component content */}
    </motion.div>
  );
}
```

### Theme Support

Always include dark mode classes:

```jsx
className={`
  bg-white dark:bg-gray-900
  text-gray-900 dark:text-white
  border-gray-200 dark:border-gray-800
  hover:bg-gray-50 dark:hover:bg-gray-800
  transition-colors duration-300
`}
```

### Animations

Use Framer Motion for smooth interactions:

```jsx
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  exit={{ opacity: 0, y: -20 }}
  transition={{ duration: 0.3 }}
>
  Content
</motion.div>
```

## 📱 Responsive Design

Breakpoints:

- **Mobile**: 0-640px (default)
- **Tablet**: 641-1024px (md)
- **Desktop**: 1025px+ (lg)

```jsx
className = "grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6";
```

## 🔧 Customization

### Change Theme Colors

Edit `tailwind.config.js`:

```js
colors: {
  primary: {
    600: "#16a34a", // Change primary color
  },
  emerald: {
    600: "#16a34a", // Change emerald color
  },
}
```

### Modify Animations

Edit `tailwind.config.js` keyframes:

```js
keyframes: {
  fadeIn: {
    "0%": { opacity: "0" },
    "100%": { opacity: "1" },
  },
}
```

### Add New Pages

1. Create file in `src/pages/NewPage.jsx`
2. Add route in `src/App.jsx`
3. Add navigation item in `src/components/Sidebar.jsx`

## 🔌 Backend Integration

### API Setup (Django)

The frontend expects these endpoints:

```
GET  /api/health/              - LLM health check
POST /api/chat/                - Chat endpoint
GET  /api/dashboard/           - Dashboard data
GET  /api/sales/               - Sales list
GET  /api/sales/{id}/          - Sale detail

WS   /ws/chat/                 - Chat WebSocket
WS   /ws/dashboard/            - Dashboard updates
```

### Authentication

Add token to all requests:

```js
// In api.js
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  headers: {
    Authorization: `Bearer ${localStorage.getItem("token")}`,
  },
});
```

## 📊 Data Format

### Dashboard Response

```json
{
  "kpi": {
    "total_sales": 125000,
    "avg_sales": 5000,
    "total_orders": 250
  },
  "top_products": [{ "product_name": "Product A", "total_sales": 25000 }],
  "category_sales": [{ "category": "Electronics", "total_sales": 50000 }],
  "monthly_sales": [{ "month": "January", "total_sales": 10000 }],
  "region_sales": [{ "region": "North", "total_sales": 30000 }],
  "forecast": [{ "forecasted_sales": 135000 }],
  "insights": [
    {
      "type": "Growth",
      "message": "Sales up 12% this period",
      "severity": "positive"
    }
  ]
}
```

## 🎯 Performance Optimization

- **Code Splitting**: Routes are lazy-loaded
- **Image Optimization**: Use appropriate sizes
- **Bundle Size**: Tree-shaking enabled
- **Caching**: API responses cached locally
- **Debouncing**: Search and filter inputs debounced

## 🧪 Testing

```bash
# Run linting
npm run lint

# Run tests (when configured)
npm run test
```

## 📈 Future Enhancements

- [ ] Loading skeletons for all pages
- [ ] Advanced data export (PDF, CSV, Excel)
- [ ] PDF report generation
- [ ] Real-time notifications
- [ ] Data visualization customization
- [ ] User role-based access control
- [ ] Advanced analytics filters
- [ ] Mobile app version

## 📄 License

Copyright © 2024 Nova AI. All rights reserved.

## 🤝 Support

For issues and feature requests, contact the development team or check documentation.

---

**Built with ❤️ for modern enterprise applications**
