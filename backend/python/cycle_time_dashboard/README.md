# 🚀 CycleFix AI - Engineering Cycle Time Dashboard

A modern, interactive dashboard for Engineering Managers focused on cycle time optimization for mid-market SaaS teams.

![Dashboard Preview](docs/dashboard-preview.png)

## Features

### 📊 Key Metrics
- **Cycle Time Tracking**: Monitor average cycle time with DORA benchmark comparison
- **Deployment Frequency**: Track deployment cadence (DORA metric)
- **Review Bottleneck %**: Identify review stage as primary bottleneck
- **Burnout Risk**: Monitor team health and workload distribution

### 🔄 Interactive Visualizations
- **Sankey/Funnel Chart**: Visualize cycle time flow through stages (Commit → Review → Deploy)
- **Workload Heatmap**: Grid view of 12 developers with color-coded load indicators
- **Interactive Tooltips**: Hover for detailed metrics and insights

### 💡 AI-Powered Insights
- **Qualitative Analysis**: Email mentions, velocity trends, timezone gaps
- **Chat Interface**: Ask questions and get AI-driven recommendations
- **Smart Recommendations**: Actionable suggestions for cycle time optimization

### ⚡ Interactivity
- **Team Selector**: Filter by team (All, Alpha, Beta, Gamma)
- **Date Range Filter**: Analyze different time periods
- **Workload Simulation**: Drag-and-drop simulation (coming soon)
- **PR Drill-down**: Click funnel stages to view detailed PR tables (coming soon)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. **Navigate to the dashboard directory:**
   ```bash
   cd backend/python/cycle_time_dashboard
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser:**
   The dashboard will automatically open at `http://localhost:8501`

## Usage

### Dashboard Sections

#### Header
- **CycleFix AI Logo**: Branding and navigation
- **Connect Buttons**: GitHub, Jira, and Gmail OAuth integration (coming soon)
- **Date Filter**: Select time range for analysis
- **Team Selector**: Filter data by team

#### Row 1 - Key Metrics (4 Cards)
1. **Cycle Time**: 8.2 days average (↑2% vs last period)
   - Elite benchmark: 1 day
2. **Deployment Frequency**: Weekly (Medium tier)
   - Target: Daily deploys
3. **Review Bottleneck**: 55% (High impact)
   - Main bottleneck stage
4. **Burnout Risk**: 32% (Warning level)
   - 4 developers at risk

#### Row 2 - Main Visualizations
- **Left (60%)**: Sankey/Funnel Chart
  - Shows cycle stage distribution
  - Hover tooltips: "Reviews: juniors overloaded Mon-Thu"
  - Click "View PR Details Table" for drill-down
- **Right (40%)**: Workload Heatmap
  - 12 developers in 3x4 grid
  - Color-coded: Green (good) → Yellow (moderate) → Red (overloaded)
  - Tooltip shows: Name, Level, PRs/week, Load %
  - "Simulate Workload Rebalance" button

#### Row 3 - Insights & AI
- **Left**: Qualitative Insights
  - Gmail analysis: "35% mention 'review backlog'"
  - Velocity trends: "Junior velocity -20% async"
  - Timezone impact: "4-6 hour delays"
  - Recommendations with specific actions
- **Right**: Chat Interface
  - Ask questions: "Why review delay?"
  - Get AI-driven answers with specific data
  - Example queries:
    - "Why is review time so high?"
    - "How to reduce burnout?"
    - "What's causing the bottleneck?"

#### Quick Actions
- **Slack Alert**: Send notifications to team channels (coming soon)
- **Export PDF**: Generate PDF reports (coming soon)
- **View Recommendations**: Detailed action items (coming soon)
- **Refresh Data**: Reload dashboard with latest data

## Configuration

### Screen Size
Optimized for: **1440x900** (can adapt to other resolutions)

### Theme
- **Dark Mode**: Professional dark theme by default
- Custom color scheme:
  - Primary: Purple gradient (#667EEA → #764BA2)
  - Success: Green (#48BB78)
  - Warning: Yellow (#ECC94B)
  - Danger: Red (#F56565)

### Data Integration (Future)

The dashboard is designed to integrate with:
- **Apache DevLake**: Pull metrics from DevLake MySQL database
- **GitHub API**: Direct GitHub metrics and PR data
- **Jira API**: Sprint and issue tracking data
- **Gmail API**: Communication analysis

To integrate with DevLake:
```python
# Example connection (uncomment in app.py)
import pymysql

connection = pymysql.connect(
    host='localhost',
    user='devlake',
    password='your_password',
    database='lake',
    charset='utf8mb4'
)
```

## Architecture

```
cycle_time_dashboard/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── config.py             # Configuration (coming soon)
├── data/
│   └── sample_data.py    # Sample data generators
└── docs/
    └── dashboard-preview.png  # Screenshot
```

## Roadmap

### Phase 1 (Current)
- ✅ Core dashboard layout
- ✅ Key metrics cards
- ✅ Sankey/Funnel visualization
- ✅ Workload heatmap
- ✅ Insights panel
- ✅ Basic chat interface

### Phase 2 (Next)
- 🔄 DevLake database integration
- 🔄 Real data queries from MySQL
- 🔄 OAuth integration (GitHub, Jira, Gmail)
- 🔄 PDF export functionality
- 🔄 Slack notifications

### Phase 3 (Future)
- 🔜 Drag-and-drop workload simulation
- 🔜 Interactive PR drill-down tables
- 🔜 Advanced AI recommendations
- 🔜 Custom team configuration
- 🔜 Historical trend analysis
- 🔜 Figma design exports

## Comparison

### CycleFix AI vs. Jellyfish
| Feature | CycleFix AI | Jellyfish |
|---------|-------------|-----------|
| Price | Open Source / Free | $30k-100k+/year |
| Setup Time | < 5 minutes | Weeks |
| Customization | Fully customizable | Limited |
| DORA Metrics | ✅ | ✅ |
| AI Insights | ✅ | ✅ |
| Self-hosted | ✅ | ❌ |
| Dark Mode | ✅ | ✅ |

## Contributing

This dashboard is part of the Apache DevLake project. Contributions are welcome!

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

Apache License 2.0 - See LICENSE file for details

## Support

- **Documentation**: https://devlake.apache.org
- **GitHub Issues**: https://github.com/apache/incubator-devlake/issues
- **Community**: Join our Slack channel

## Screenshots

### Full Dashboard View
![Full Dashboard](docs/dashboard-full.png)

### Sankey Chart Detail
![Sankey Chart](docs/sankey-detail.png)

### Workload Heatmap
![Heatmap](docs/heatmap-detail.png)

### Chat Interface
![Chat](docs/chat-interface.png)

---

**Built with ❤️ for Engineering Managers**

*Making cycle time optimization accessible to mid-market SaaS teams*
