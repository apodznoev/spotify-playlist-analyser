# Complete Setup Guide - Spotify Liked Songs Analyzer

### How It Works:
1. You click "Authorize" → Spotify redirects to `http://127.0.0.1:8888/callback?code=ABC123`
2. Your browser tries to open that URL (which "fails" since no server is running)
3. You copy the entire URL from your browser
4. Paste it into the terminal
5. Spotipy extracts the authorization code and gets your access token

**Benefits**:
- ✅ No public server needed for personal projects
- ✅ More secure - everything stays on your machine
- ✅ Standard OAuth 2.0 flow for desktop apps
- ✅ Complies with Spotify's 2024/2025 security requirements

---

## Step-by-Step Setup

### Part 1: Create Spotify Developer App (5 minutes)

#### 1.1 Access Spotify Dashboard

Open this URL in your browser:
```
https://developer.spotify.com/dashboard
```

**Log in** with your regular Spotify account (the one with your liked songs).

#### 1.2 Create a New App

1. Click the **"Create app"** button (green button, top right)
2. Fill in the form:

   ```
   App name: My Liked Songs Analyzer
   App description: Personal tool to analyze my music taste
   Website: (leave blank or use: http://127.0.0.1)
   Redirect URI: http://127.0.0.1:8888/callback
   ```
   
   **⚠️ IMPORTANT**: Use `127.0.0.1` (the IP address), NOT `localhost`!
   Spotify recently changed their security policy and no longer accepts localhost URLs.

3. **Check the box**: ☑️ "I understand and agree with Spotify's Developer Terms of Service and Design Guidelines"

4. Click **"Save"**

#### 1.3 Get Your Credentials

After creating the app, you'll see your app dashboard:

1. You'll immediately see your **Client ID** - copy it somewhere
2. Click **"Show client secret"** and copy that too
3. Keep these safe but don't worry - they're for read-only access to your own data

**Important**: These are YOUR credentials for YOUR app accessing YOUR data. This isn't a public app, so you don't need Spotify to verify anything.

#### 1.4 Verify Redirect URI

The redirect URI should already be set from step 1.2, but let's verify:

1. Click **"Settings"** (top right of your app dashboard)
2. Scroll to **"Redirect URIs"**
3. Verify it shows: `http://127.0.0.1:8888/callback`
4. If not, click **"Edit Settings"**, add it, and **"Save"**

**Screenshot reference** (what you should see):
```
Redirect URIs
http://127.0.0.1:8888/callback                [Delete]
[Add another redirect URI]
```

**⚠️ IMPORTANT**: Must be `127.0.0.1` (IP address), NOT `localhost`. Spotify's new security policy requires this!

---

### Part 2: Configure the Analyzer (2 minutes)

#### 2.1 Edit Your .env File

Open the `.env` file in this directory and paste your credentials:

```bash
# Open in your favorite editor:
nano .env
# or
code .env
# or
vim .env
```

Replace the placeholder text:

```env
SPOTIFY_CLIENT_ID=paste_your_actual_client_id_here
SPOTIFY_CLIENT_SECRET=paste_your_actual_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

**Example** (with fake credentials):
```env
SPOTIFY_CLIENT_ID=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
SPOTIFY_CLIENT_SECRET=z9y8x7w6v5u4t3s2r1q0p9o8n7m6l5k4
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

**⚠️ CRITICAL**: Use `127.0.0.1:8888`, NOT `localhost:8888`!

Save and close the file.

#### 2.2 Verify Your .env File

```bash
# Make sure it looks good (your actual credentials will show):
cat .env
```

---

### Part 3: Install Dependencies (2 minutes)

#### Option A: Use the Setup Script (Recommended)

```bash
cd spotify-playlist-analyser
./setup.sh
```

#### Option B: Manual Installation

```bash
cd spotify-playlist-analyser

# Activate virtual environment
source .venv/bin/activate

# Install packages (without SSL issues)
pip install --upgrade pip
pip install spotipy pandas matplotlib seaborn python-dotenv

# Create output directory
mkdir -p output
```

**If you get SSL certificate errors**, try:
```bash
# Install certificates (macOS)
/Applications/Python*/Install\ Certificates.command

# Or use this flag:
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org spotipy pandas matplotlib seaborn python-dotenv
```

---

### Part 4: Run the Analyzer (10-15 minutes)

#### 4.1 First Run - Authorization

```bash
# Make sure you're in the right directory
cd spotify-playlist-analyser

# Activate environment
source .venv/bin/activate

# Run the analyzer
python analyzer.py
```

#### 4.2 Authorize the App

**What happens next:**

1. **Browser opens automatically** showing Spotify authorization page
   - If browser doesn't open, copy the URL from terminal and open manually

2. **Log in to Spotify** (if not already)

3. **Click "Agree"** to grant read access to your liked songs

4. **Your browser redirects** to something like:
   ```
   http://127.0.0.1:8888/callback?code=AQD...very_long_code...xyz
   ```
   
   The page might show **"This site can't be reached"** - **this is normal!**

5. **Copy the ENTIRE URL** from your browser's address bar
   - Include everything: `http://127.0.0.1:8888/callback?code=...`

6. **Paste it into the terminal** when prompted:
   ```
   Enter the URL you were redirected to: 
   ```

7. Press **Enter**

#### 4.3 Watch the Magic Happen

The analyzer will now:

```
Starting Spotify Liked Songs Analysis...
================================================================================
Fetching liked songs...
Fetched 50 songs so far...
Fetched 100 songs so far...
Fetched 150 songs so far...
...
Total liked songs fetched: 1234

Extracting track information...

Fetching genre information for artists...
Processed 50 / 342 artists...
Processed 100 / 342 artists...
...

Analyzing data for the last 5 years...

Creating visualizations...
Visualizations saved to output/ directory

Generating text report...
Text report saved to output/analysis_report.txt

Saving raw data...
Raw data saved to output/liked_songs_data.csv

================================================================================
Analysis complete!
Check the 'output/' directory for results.
================================================================================
```

**Time**: Depends on your library size
- 500 songs: ~5 minutes
- 1000 songs: ~8 minutes  
- 2000+ songs: ~15 minutes

**Note**: After first authorization, a `.cache` file is created. Future runs won't need authorization!

---

### Part 5: View Your Results

```bash
# List generated files
ls -lh output/

# View the text report
cat output/analysis_report.txt

# Open visualizations
open output/  # macOS - opens in Finder
```

**Generated files:**
- `top_genres.png` - Your favorite genres
- `top_artists.png` - Your favorite artists
- `songs_per_year.png` - When you added songs
- `genre_trends.png` - How your taste evolved
- `analysis_report.txt` - Detailed statistics
- `liked_songs_data.csv` - Raw data for Excel/Python

---

## Customizing the Analysis

### Analyze Different Time Periods

Edit `analyzer.py`, go to the last line and change:

```python
# Default - last 5 years
analyzer.run_analysis(recent_years=5)

# Last 3 years only
analyzer.run_analysis(recent_years=3)

# Last 10 years
analyzer.run_analysis(recent_years=10)

# All time (use a big number)
analyzer.run_analysis(recent_years=50)
```

Then run again:
```bash
python analyzer.py
```

---

## Troubleshooting

### "Could not authenticate with Spotify"

**Check your .env file:**
```bash
cat .env
```

Make sure:
- ✅ Client ID is correct (32 characters, alphanumeric)
- ✅ Client Secret is correct (32 characters, alphanumeric)
- ✅ No extra spaces or quotes
- ✅ Redirect URI is exactly: `http://127.0.0.1:8888/callback` (NOT localhost!)

**Try again:**
```bash
# Delete cache and retry
rm .cache
python analyzer.py
```

### "Redirect URI mismatch"

The redirect URI in your Spotify app settings must **exactly** match the one in `.env`:
- Both must be: `http://127.0.0.1:8888/callback`
- Check for typos, http vs https, trailing slashes
- Make sure you're using `127.0.0.1` and NOT `localhost`

### "No module named 'spotipy'"

You forgot to activate the virtual environment:
```bash
source .venv/bin/activate
# You should see (.venv) in your prompt
python analyzer.py
```

### "SSL Certificate Error" during pip install

Try these in order:

```bash
# 1. Install certificates (macOS)
/Applications/Python*/Install\ Certificates.command

# 2. Upgrade certifi
pip install --upgrade certifi

# 3. Use trusted host flags
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org spotipy
```

### "Most artists have no genres"

This is normal! Spotify's API doesn't have genre data for all artists:
- Indie/new artists often have no genres
- Podcast/soundtrack artists may have no genres
- Classical music often has limited genre data

The tool will still show genres for artists that have them.

### Script is very slow

If you have 5000+ songs, it can take 20-30 minutes because:
1. Fetching all songs from Spotify API
2. Fetching artist details for every unique artist (with rate limiting)
3. Processing and generating visualizations

**This is normal** - grab a coffee! ☕

---

## Privacy & Security

### What Data is Accessed?
- ✅ Your liked songs (read-only)
- ✅ Artist information (public data)
- ❌ NO access to: playlists, history, profile, friends, etc.

### Where is Data Stored?
- ✅ Everything stays on YOUR computer
- ✅ No data sent to any external service (except Spotify API to fetch it)
- ✅ All output files are local in the `output/` directory

### Can Others Use My App Credentials?
- Your Client ID/Secret are tied to YOUR Spotify account
- Others would need to authorize with THEIR Spotify account
- Each person needs their own Spotify Developer app for personal use

---

## What You'll Learn About Your Music Taste

### Genre Insights 🎸
- "I thought I liked rock, but 40% is actually indie folk!"
- "My top genre is 'bedroom pop' - didn't even know that was a thing"
- "I've been getting into jazz over the last 2 years"

### Artist Insights 🎤
- "I have 47 songs from this one artist?!"
- "My top 5 artists make up 25% of my liked songs"
- "I discovered so many new artists in 2024"

### Time-Based Insights 📅
- "I added 300 songs in 2023 vs only 50 in 2024"
- "My taste completely changed after 2022"
- "I go through phases - huge spikes in certain months"

### Surprising Discoveries 🎵
- Hidden patterns in your listening habits
- Genres you didn't realize you liked
- How much your taste evolved over time

---

## Next Steps

Once you have your results:

1. **Share insights** with friends (screenshots of charts)
2. **Explore the CSV** in Excel/Google Sheets for custom analysis
3. **Re-run periodically** to track how your taste changes
4. **Modify the code** to add custom analysis (e.g., tempo, energy, etc.)

---

**Need help?** Check:
- `README.md` - Full documentation
- `QUICKSTART.md` - Quick reference
- `analyzer.py` - Well-commented source code

Happy analyzing! 🎶📊

