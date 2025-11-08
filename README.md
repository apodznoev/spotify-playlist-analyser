# Spotify Liked Songs Analyzer

A Python tool to analyze your Spotify "Liked Songs" playlist, providing insights into your music taste including genres, artists, and trends over time.

## Features

- 📊 **Genre Analysis**: Discover your most-listened genres with detailed statistics
- 🎤 **Artist Analysis**: Find out which artists you've liked the most
- 📅 **Temporal Analysis**: See how your music taste evolves over the years
- 📈 **Visualizations**: Beautiful charts and graphs for easy understanding
- 📄 **Detailed Reports**: Comprehensive text reports and CSV exports

## Setup

### 1. Create Spotify App

1. Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Log in with your Spotify account
3. Click "Create an App"
4. Fill in the app name and description (e.g., "Liked Songs Analyzer")
5. Accept the terms and create
6. Note your **Client ID** and **Client Secret**
7. Click "Edit Settings"
8. Add `http://127.0.0.1:8888/callback` to the Redirect URIs (NOT localhost - use the IP!)
9. Save

### 2. Install Dependencies

```bash
# Activate virtual environment
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Spotify credentials:

```
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

## Usage

### Basic Analysis

Run the analyzer with default settings (analyzes last 5 years):

```bash
python analyzer.py
```

### Custom Time Range

To analyze a different time range, modify the `run_analysis()` call in `analyzer.py`:

```python
analyzer.run_analysis(recent_years=10)  # Analyze last 10 years
```

### First Run

On the first run, a browser window will open asking you to authorize the application. Log in with your Spotify account and authorize. You'll be redirected to a URL - copy the entire URL from your browser's address bar and paste it into the terminal when prompted.

## Output

The analyzer creates an `output/` directory with:

### Visualizations
- `top_genres.png` - Bar chart of your top 20 genres
- `top_artists.png` - Bar chart of your top 20 artists
- `songs_per_year.png` - Timeline of songs added per year
- `genre_trends.png` - Line chart showing how genre preferences evolved

### Reports
- `analysis_report.txt` - Detailed text report with:
  - Top 30 genres with percentages
  - Top 30 artists with percentages
  - Year-by-year breakdown with top 5 genres and artists per year
  
### Raw Data
- `liked_songs_data.csv` - Complete dataset for custom analysis

## Example Output

```
Starting Spotify Liked Songs Analysis...
================================================================================
Fetching liked songs...
Fetched 50 songs so far...
Fetched 100 songs so far...
...
Total liked songs fetched: 1234

Extracting track information...

Fetching genre information for artists...
Processed 50 / 342 artists...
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

## Troubleshooting

### Authentication Issues
- Make sure your `.env` file has correct credentials
- Ensure the redirect URI in your Spotify app settings matches exactly: `http://127.0.0.1:8888/callback` (NOT localhost!)
- Delete the `.cache` file if you're getting auth errors and try again

### Rate Limiting
- The Spotify API has rate limits. If you have many songs (>5000), the script might take several minutes
- If you hit rate limits, the script will fail. Try again after a few minutes

### No Genres Found
- Some artists don't have genre information in Spotify's database
- Newer or less popular artists may have empty genre lists

## Data Privacy

This tool:
- Runs entirely locally on your machine
- Only requests read access to your liked songs
- Does not store or transmit your data anywhere
- All output files are saved locally in the `output/` directory

## License

MIT License - feel free to use and modify as needed!

