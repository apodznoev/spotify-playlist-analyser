# Quick Start Guide

## 1. Set Up Spotify App (One-time setup)

### Create Your Spotify Developer Application

1. Visit: https://developer.spotify.com/dashboard
2. Log in with your Spotify account
3. Click **"Create an App"**
4. Name it: `My Liked Songs Analyzer` (or any name you prefer)
5. Description: `Analyze my liked songs`
6. Check the terms and click **"Create"**

### Get Your Credentials

1. On your app's dashboard, you'll see:
   - **Client ID** (copy this)
   - Click **"Show Client Secret"** and copy that too

### Configure Redirect URI

1. Click **"Edit Settings"** on your app dashboard
2. In **"Redirect URIs"**, add: `http://127.0.0.1:8888/callback` (use the IP address, NOT localhost!)
3. Click **"Add"**
4. Scroll down and click **"Save"**

## 2. Configure the Analyzer

Edit the `.env` file in this directory and replace the placeholders:

```bash
SPOTIFY_CLIENT_ID=paste_your_client_id_here
SPOTIFY_CLIENT_SECRET=paste_your_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

## 3. Install Dependencies

Run the setup script:

```bash
./setup.sh
```

Or manually:

```bash
source .venv/bin/activate
pip install spotipy pandas matplotlib seaborn python-dotenv
```

## 4. Run the Analysis

```bash
source .venv/bin/activate
python analyzer.py
```

### First Time Authorization

- A browser window will open
- Log in to Spotify and click **"Agree"**
- You'll be redirected to a URL like: `http://127.0.0.1:8888/callback?code=...`
- **Copy the entire URL from your browser's address bar**
- Paste it into the terminal when prompted
- Press Enter

The authorization is saved, so you won't need to do this again!

## 5. View Results

Check the `output/` directory for:
- 📊 **Visualizations** (PNG charts)
- 📄 **Text report** (analysis_report.txt)
- 📈 **Raw data** (CSV file for custom analysis)

## Customization

### Analyze Different Time Ranges

Edit `analyzer.py` and change the last line:

```python
# Analyze last 3 years
analyzer.run_analysis(recent_years=3)

# Analyze last 10 years
analyzer.run_analysis(recent_years=10)

# Analyze all time (use a large number)
analyzer.run_analysis(recent_years=100)
```

## Troubleshooting

### "Could not authenticate with Spotify"
- Double-check your Client ID and Secret in `.env`
- Make sure the redirect URI is exactly: `http://127.0.0.1:8888/callback`
- Try deleting the `.cache` file and running again

### "SSL Certificate Error"
```bash
# On macOS, you may need to install certificates:
/Applications/Python\ 3.*/Install\ Certificates.command

# Or upgrade certifi:
pip install --upgrade certifi
```

### Script runs but no genres found
- This is normal for some artists - Spotify doesn't have genre data for everyone
- Newer/indie artists often don't have genres assigned yet

## What You'll Learn

### Genre Analysis
- Top genres across your liked songs
- Genre trends over time
- Year-by-year genre breakdown

### Artist Analysis
- Your most-liked artists
- How many songs per artist
- Artist distribution by year

### Temporal Insights
- When you added the most songs
- How your taste evolved
- Recent vs. older preferences

---

**Note**: All processing happens locally on your computer. Your data stays private!

