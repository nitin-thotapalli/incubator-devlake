# 🚀 CycleFix AI - Quick Start Guide

Get the dashboard running in **under 5 minutes**!

## Option 1: Run Locally (Recommended for Development)

### Prerequisites
- Python 3.8 or higher installed
- pip package manager

### Steps

1. **Navigate to the dashboard directory:**
   ```bash
   cd backend/python/cycle_time_dashboard
   ```

2. **Run the launcher script:**
   ```bash
   ./run.sh
   ```

   This will:
   - Create a virtual environment (if needed)
   - Install all dependencies
   - Start the Streamlit server

3. **Open your browser:**
   The dashboard will automatically open at `http://localhost:8501`

**That's it!** 🎉

---

## Option 2: Run with Docker

### Prerequisites
- Docker and Docker Compose installed

### Steps

1. **Navigate to the dashboard directory:**
   ```bash
   cd backend/python/cycle_time_dashboard
   ```

2. **Copy environment file (first time only):**
   ```bash
   cp .env.example .env
   ```

3. **Run with Docker:**
   ```bash
   ./run.sh --docker
   ```

   Or manually:
   ```bash
   docker-compose up -d
   ```

4. **Open your browser:**
   Navigate to `http://localhost:8501`

### Docker Commands
```bash
# View logs
docker-compose logs -f

# Stop the dashboard
docker-compose down

# Restart
docker-compose restart

# Rebuild after changes
docker-compose up -d --build
```

---

## Option 3: Manual Installation

If you prefer manual control:

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

---

## First Time Setup

### 1. View Sample Data
The dashboard comes with realistic sample data pre-loaded. You can start exploring immediately!

### 2. Configure Integrations (Optional)

To connect to real data sources:

1. **Copy environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` with your credentials:**
   ```bash
   nano .env  # or use your preferred editor
   ```

3. **Restart the dashboard:**
   ```bash
   ./run.sh
   ```

### 3. Explore Features

Try these actions:
- ✅ Change the date range filter
- ✅ Switch between teams
- ✅ Hover over the Sankey chart for insights
- ✅ Click "Simulate Workload Rebalance" button
- ✅ Ask the AI assistant a question in the chat
- ✅ Click "Send Slack Alert" to test notifications

---

## Troubleshooting

### Port Already in Use
If port 8501 is already in use:

```bash
# Find process using the port
lsof -i :8501

# Kill the process
kill -9 <PID>

# Or run on different port
streamlit run app.py --server.port 8502
```

### Dependencies Issue
```bash
# Upgrade pip first
pip install --upgrade pip

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Docker Issues
```bash
# Check Docker status
docker ps

# View container logs
docker-compose logs cyclefix-dashboard

# Restart fresh
docker-compose down -v
docker-compose up -d --build
```

---

## Next Steps

1. **Customize the dashboard**: Edit `app.py` to modify visualizations
2. **Connect to DevLake**: Configure database connection in `.env`
3. **Add your team data**: Replace sample data with real metrics
4. **Setup integrations**: Configure GitHub, Jira, Gmail OAuth

---

## Need Help?

- 📖 Full documentation: See `README.md`
- 🐛 Report issues: GitHub Issues
- 💬 Community: Join our Slack channel

---

**Happy optimizing!** 🚀

Built with ❤️ for Engineering Managers
