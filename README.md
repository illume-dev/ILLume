# Illume Analytics Platform

A sophisticated React application for advanced data analytics, visualization, and AI-powered storytelling with enterprise-grade features.

## 🚀 Enhanced Features

### 🎨 **Sophisticated Landing Page**
- **Advanced Animations**: Particle effects, mouse-following gradients, and smooth transitions
- **Interactive Elements**: Floating particles, gradient animations, and hover effects
- **Modern Design**: Glassmorphism effects, gradient backgrounds, and responsive layout
- **Performance Metrics**: Real-time statistics display with animated counters

### 🤖 **AI-Powered Data Visualization**
- **9 Chart Types**: Including AI-powered Predictive Bar and Line charts with future forecasting
- **Intelligent Recommendations**: AI agent analyzes your data and suggests optimal visualizations
- **Future Predictions**: Advanced forecasting with confidence intervals and trend analysis
- **Smart Column Selection**: AI automatically selects the best columns for visualization
- **Real-time Insights**: AI-generated insights about trends, correlations, and patterns
- **Color Schemes**: 6 professional color palettes (Default, Ocean, Sunset, Forest, Purple, Gradient)
- **Data Point Control**: Adjustable data point limits (10-500 points)
- **Prediction Controls**: Customizable prediction periods (5-20 future points)
- **Interactive Controls**: Grid toggle, tooltip customization, and real-time updates
- **Visual Enhancements**: Custom styling, animations, and responsive design

### 🔮 **Advanced AI Forecasting**
- **Mistral AI Integration**: Powered by Mistral-7B-Instruct for intelligent insights
- **Multiple Algorithms**: Linear regression, moving average, and exponential smoothing
- **Ensemble Forecasting**: Weighted combination of multiple forecasting methods
- **Confidence Intervals**: Statistical confidence bands with uncertainty quantification
- **Trend Analysis**: Automatic trend detection and strength assessment
- **Risk Assessment**: Volatility analysis and business risk indicators
- **Interactive Controls**: Customizable forecast periods and column selection
- **Real-time Insights**: AI-generated business recommendations and strategic guidance

### 💬 **Professional AI Chatbot Assistant**
- **Intelligent Data Analysis**: Understands your entire dataset regardless of size
- **Visualization Recommendations**: Suggests optimal chart types based on data structure
- **Real-time Insights**: Provides instant analysis of patterns, trends, and correlations
- **Data Quality Assessment**: Evaluates completeness, consistency, and accuracy
- **Predictive Analytics**: Generates forecasts and trend analysis
- **Natural Language Interface**: Chat naturally about your data and get professional responses
- **Context-Aware**: Remembers your data structure and provides relevant suggestions
- **Interactive Guidance**: Helps users navigate through complex data analysis tasks
- **Mistral AI Powered**: Enhanced with Mistral-7B-Instruct for superior analytical insights

### 🧠 **AI-Powered Backend Analytics Engine**
- **Advanced Pattern Detection**: 6 sophisticated pattern analysis algorithms (Backend Service)
- **Statistical Analysis**: Comprehensive statistical summaries and quality assessments (Backend Service)
- **Correlation Analysis**: Multi-variable relationship detection with confidence scores (Backend Service)
- **Outlier Detection**: IQR-based anomaly identification with detailed reporting (Backend Service)
- **Distribution Analysis**: Normality testing, skewness, and kurtosis analysis (Backend Service)
- **Clustering Analysis**: K-means clustering with silhouette scoring (Backend Service)
- **AI Recommendations**: Prioritized actionable insights with impact assessment (Backend Service)
- **Quality Metrics**: Data completeness, consistency, and accuracy scoring (Backend Service)



### 🎯 **User Experience Enhancements**
- **Smooth Animations**: Framer Motion powered transitions and micro-interactions
- **Responsive Design**: Optimized for all screen sizes and devices
- **Loading States**: Elegant loading animations and progress indicators
- **Error Handling**: Comprehensive error states with recovery options
- **Accessibility**: WCAG compliant design with keyboard navigation
- **Performance**: Optimized rendering and data processing

## 🚀 Quick Start

1. **Install dependencies:**
```bash
npm install
```

2. **Configure Firebase:**
   - Create a Firebase project at https://console.firebase.google.com
   - Enable Authentication (Email/Password + Google)
   - Create Firestore database
   - Update `src/firebase/config.js` with your Firebase configuration

3. **Start the development server:**
```bash
npm start
```

4. **Open your browser:**
   Navigate to [http://localhost:3000](http://localhost:3000)

5. **Upload your data:**
   Upload your CSV files to experience the advanced analytics features

## Firebase Setup

Replace the placeholder values in `src/firebase/config.js`:

```javascript
const firebaseConfig = {
  apiKey: "your-api-key",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project-id",
  storageBucket: "your-project.appspot.com",
  messagingSenderId: "123456789",
  appId: "your-app-id"
};
```

## 🛠️ Technology Stack

### Frontend
- **React 18** - Modern React with hooks and concurrent features
- **Firebase** - Authentication, Firestore database, and hosting
- **Framer Motion** - Advanced animations and micro-interactions
- **Recharts** - Professional data visualization library with prediction capabilities
- **Tailwind CSS** - Utility-first CSS framework with custom components
- **Papa Parse** - High-performance CSV parsing
- **Lucide React** - Beautiful, customizable icons
- **Custom CSS** - Advanced animations, glassmorphism, and visual effects

### Backend AI Engine
- **Python Flask** - RESTful API for AI analytics
- **TensorFlow** - Deep learning for advanced pattern recognition
- **Scikit-learn** - Machine learning algorithms for predictions and clustering
- **Pandas & NumPy** - Data manipulation and numerical computing
- **SciPy** - Statistical analysis and hypothesis testing
- **Advanced Analytics Engine** - Custom algorithms for predictive analytics

## 🤖 AI-Powered Advanced Usage

### AI-Enhanced Data Visualization
- **Predictive Charts**: AI-powered bar and line charts with future forecasting
- **Smart Recommendations**: AI analyzes your data structure and recommends optimal visualizations
- **Automatic Insights**: Real-time AI-generated insights about trends, correlations, and patterns
- **Intelligent Column Selection**: AI automatically selects the most relevant columns
- **Chart Types**: Choose from 9 different visualization types including predictive models
- **Color Customization**: Select from 6 professional color schemes
- **Prediction Controls**: Adjust prediction periods (5-20 future points) with confidence intervals
- **Interactive Features**: Toggle grid, tooltips, predictions, and real-time updates

### Advanced AI Analytics Engine
- **Multi-Algorithm Predictions**: Ensemble methods combining linear regression and exponential smoothing
- **Confidence Intervals**: Statistical confidence bands with decreasing certainty over time
- **Pattern Recognition**: 6 sophisticated algorithms for trend, correlation, and anomaly detection
- **Statistical Analysis**: Comprehensive statistical summaries and quality assessments
- **Clustering Analysis**: K-means clustering with silhouette scoring
- **Time Series Analysis**: Seasonality detection and trend decomposition
- **Risk Assessment**: Data quality scoring and analytical risk evaluation
- **Visualization Intelligence**: Context-aware chart type recommendations



## AI-Enhanced Usage Flow

1. **Landing Page**: Welcome screen with AI-powered feature overview
2. **Authentication**: Sign up or sign in
3. **Data Upload**: Upload CSV files via drag-and-drop
4. **Data Cleaning**: Automatic data cleaning and optimization
5. **AI Analysis**: Backend AI engine analyzes data structure and patterns
6. **Smart Visualization**: AI recommends optimal charts and automatically selects columns
7. **Predictive Analytics**: View future predictions with confidence intervals


## 🚀 AI Backend Setup

### Python Dependencies
```bash
pip install -r requirements.txt
```

### Start AI Analytics Engine
```bash
python analytics_api.py
```

The AI backend runs on `http://localhost:5000` and provides:
- `/api/analyze-json` - Comprehensive data analysis
- `/api/predict` - Advanced prediction generation
- `/api/health` - Health check endpoint

### AI Features
- **Automatic Data Analysis**: Upload data and get instant AI insights
- **Smart Recommendations**: AI suggests the best visualization types
- **Future Predictions**: Advanced forecasting with multiple algorithms
- **Pattern Detection**: Automatic trend, correlation, and anomaly detection
- **Statistical Intelligence**: Comprehensive data quality assessment

## File Structure

```
src/
├── components/
│   ├── Auth/
│   │   ├── AuthContainer.js
│   │   ├── Login.js
│   │   └── Signup.js
│   ├── Profile/
│   │   └── UserProfile.js
│   ├── LandingPage.js
│   ├── Sidebar.js
│   ├── DataUpload.js
│   ├── DataCleaning.js
│   ├── DataSummary.js
│   ├── DataVisualization.js (AI-Enhanced)
│   ├── AIAnalytics.js
│   └── AIChatbot.js (Professional AI Assistant)
├── services/
│   └── aiAgent.js (AI Service Layer)
├── firebase/
│   └── config.js
├── hooks/
│   └── useAuth.js
├── App.js
└── index.js

# Backend AI Engine
analytics_api.py (Flask API)
analytics_engine.py (AI Analytics Engine)
requirements.txt (Python Dependencies)
```

## Data Requirements

- CSV format with headers in the first row
- Maximum file size: 5GB
- Supports numeric and text data types
- Clean data recommended for optimal results
- AI Chatbot works with any data size and complexity

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.