#!/bin/bash
set -e

echo "🚀 Starting Full AI-Centric Test Platform Run"

# Step 1: Setup environment
if [ ! -d "venv" ]; then
  echo "📦 Creating virtual environment..."
  python3 -m venv venv
fi

source venv/bin/activate
pip install -q --upgrade pip
pip install -q -r requirements.txt

# Step 2: Install browsers for Playwright
playwright install --with-deps || true

# Step 3: Run pytest
echo "🧪 Running all tests..."
pytest -q --disable-warnings --alluredir=results/allure

# Step 4: Generate Allure report
echo "📊 Generating Allure HTML report..."
python framework/generate_allure_report.py

# Step 5: Run AI summary (optional OpenAI key)
echo "🤖 Generating AI QA summary..."
python run_tests.py

# Step 6: Launch dashboard
echo "🌐 Launching Flask dashboard (http://localhost:5000)..."
python orchestrator/scheduler.py || true
python orchestrator/aggregator.py || true
python services/dashboard_app.py
