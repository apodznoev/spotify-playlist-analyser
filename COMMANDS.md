# Quick Command Reference

## Initial Setup (One Time Only)

```bash
# 1. Navigate to project
cd spotify-playlist-analyser

# 2. Create Spotify app at: https://developer.spotify.com/dashboard
#    - Add redirect URI: http://127.0.0.1:8888/callback (NOT localhost!)
#    - Copy Client ID and Client Secret

# 3. Edit .env file with your credentials
nano .env

# 4. Run setup
./setup.sh
```

## Running the Analyzer

```bash
# Navigate to project
cd spotify-playlist-analyser

# Activate virtual environment
source .venv/bin/activate

# Run analysis
python analyzer.py

# First time: authorize in browser, copy full URL, paste in terminal
```

## Viewing Results

```bash
# Open output folder
open output/

# Read text report
cat output/analysis_report.txt

# View first 20 lines
head -20 output/analysis_report.txt

# Open CSV in default app
open output/liked_songs_data.csv
```

## Customization

```bash
# Edit analyzer to change time range
nano analyzer.py
# Change last line: analyzer.run_analysis(recent_years=10)

# Re-run after changes
python analyzer.py
```

## Troubleshooting

```bash
# Reset authorization
rm .cache
python analyzer.py

# Check .env configuration
cat .env

# Reinstall dependencies
source .venv/bin/activate
pip install --upgrade spotipy pandas matplotlib seaborn python-dotenv

# Check if venv is activated (should see (.venv) in prompt)
which python
```

## SSL Certificate Issues (macOS)

```bash
# Option 1: Install certificates
/Applications/Python*/Install\ Certificates.command

# Option 2: Use trusted hosts
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org spotipy pandas matplotlib seaborn python-dotenv
```

