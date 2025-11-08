"""
Spotify Liked Songs Analyzer
Analyzes your Spotify liked songs by genres, artists, and time periods.
"""

import os
import json
from datetime import datetime
from collections import Counter, defaultdict
from typing import List, Dict, Any

import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load environment variables
load_dotenv()


class SpotifyAnalyzer:
    """Analyzes Spotify liked songs."""

    def __init__(self):
        """Initialize Spotify client with authentication."""
        scope = "user-library-read"
        self.sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
                client_id=os.getenv("SPOTIFY_CLIENT_ID"),
                client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
                redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
                scope=scope,
            )
        )
        self.tracks_data = []

    def fetch_liked_songs(self) -> List[Dict[str, Any]]:
        """Fetch all liked songs from Spotify."""
        print("Fetching liked songs...")
        results = []
        offset = 0
        limit = 50

        while True:
            response = self.sp.current_user_saved_tracks(limit=limit, offset=offset)
            if not response["items"]:
                break

            results.extend(response["items"])
            offset += limit
            print(f"Fetched {len(results)} songs so far...")

            if len(response["items"]) < limit:
                break

        print(f"Total liked songs fetched: {len(results)}")
        return results

    def extract_track_info(self, liked_songs: List[Dict[str, Any]]) -> pd.DataFrame:
        """Extract relevant information from liked songs."""
        print("\nExtracting track information...")
        tracks_data = []

        for item in liked_songs:
            track = item["track"]
            added_at = datetime.strptime(item["added_at"], "%Y-%m-%dT%H:%M:%SZ")

            # Get artist IDs to fetch genres
            artist_ids = [artist["id"] for artist in track["artists"]]
            artist_names = [artist["name"] for artist in track["artists"]]

            track_info = {
                "name": track["name"],
                "artist_names": artist_names,
                "artist_ids": artist_ids,
                "album": track["album"]["name"],
                "added_at": added_at,
                "year_added": added_at.year,
                "popularity": track["popularity"],
                "track_id": track["id"],
            }
            tracks_data.append(track_info)

        return pd.DataFrame(tracks_data)

    def fetch_genres_for_artists(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fetch genres for all artists (batch processing)."""
        print("\nFetching genre information for artists...")

        # Get unique artist IDs
        all_artist_ids = set()
        for artist_ids in df["artist_ids"]:
            all_artist_ids.update(artist_ids)

        # Fetch artist info in batches (Spotify API allows max 50 per request)
        artist_genres = {}
        artist_ids_list = list(all_artist_ids)
        batch_size = 50

        for i in range(0, len(artist_ids_list), batch_size):
            batch = artist_ids_list[i : i + batch_size]
            artists_info = self.sp.artists(batch)

            for artist in artists_info["artists"]:
                if artist:  # Check if artist info is not None
                    artist_genres[artist["id"]] = artist["genres"]

            print(f"Processed {min(i + batch_size, len(artist_ids_list))} / {len(artist_ids_list)} artists...")

        # Add genres to dataframe
        df["genres"] = df["artist_ids"].apply(
            lambda ids: [genre for artist_id in ids for genre in artist_genres.get(artist_id, [])]
        )

        return df

    def analyze_by_year(self, df: pd.DataFrame, recent_years: int = 5) -> Dict[str, Any]:
        """Analyze genres and artists by year."""
        print(f"\nAnalyzing data for the last {recent_years} years...")

        current_year = datetime.now().year
        cutoff_year = current_year - recent_years

        # Filter for recent years
        recent_df = df[df["year_added"] >= cutoff_year].copy()

        # Genres analysis
        all_genres = []
        for genres_list in recent_df["genres"]:
            all_genres.extend(genres_list)

        genre_counts = Counter(all_genres)

        # Artists analysis
        all_artists = []
        for artists_list in recent_df["artist_names"]:
            all_artists.extend(artists_list)

        artist_counts = Counter(all_artists)

        # Year-by-year breakdown
        yearly_data = defaultdict(lambda: {"genres": Counter(), "artists": Counter(), "count": 0})

        for _, row in recent_df.iterrows():
            year = row["year_added"]
            yearly_data[year]["count"] += 1

            for genre in row["genres"]:
                yearly_data[year]["genres"][genre] += 1

            for artist in row["artist_names"]:
                yearly_data[year]["artists"][artist] += 1

        return {
            "recent_df": recent_df,
            "genre_counts": genre_counts,
            "artist_counts": artist_counts,
            "yearly_data": dict(yearly_data),
            "total_songs": len(recent_df),
        }

    def create_visualizations(self, df: pd.DataFrame, analysis: Dict[str, Any], output_dir: str = "output"):
        """Create visualizations for the analysis."""
        print("\nCreating visualizations...")

        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)

        # Set style
        sns.set_style("whitegrid")
        plt.rcParams["figure.figsize"] = (15, 8)

        # 1. Top Genres
        top_genres = analysis["genre_counts"].most_common(20)
        if top_genres:
            plt.figure(figsize=(15, 8))
            genres, counts = zip(*top_genres)
            plt.barh(range(len(genres)), counts)
            plt.yticks(range(len(genres)), genres)
            plt.xlabel("Number of Songs")
            plt.title("Top 20 Genres in Your Liked Songs (Recent Years)")
            plt.tight_layout()
            plt.savefig(f"{output_dir}/top_genres.png", dpi=300, bbox_inches="tight")
            plt.close()

        # 2. Top Artists
        top_artists = analysis["artist_counts"].most_common(20)
        if top_artists:
            plt.figure(figsize=(15, 8))
            artists, counts = zip(*top_artists)
            plt.barh(range(len(artists)), counts)
            plt.yticks(range(len(artists)), artists)
            plt.xlabel("Number of Songs")
            plt.title("Top 20 Artists in Your Liked Songs (Recent Years)")
            plt.tight_layout()
            plt.savefig(f"{output_dir}/top_artists.png", dpi=300, bbox_inches="tight")
            plt.close()

        # 3. Songs added per year
        yearly_counts = df.groupby("year_added").size()
        plt.figure(figsize=(15, 6))
        yearly_counts.plot(kind="bar")
        plt.xlabel("Year")
        plt.ylabel("Number of Songs Added")
        plt.title("Songs Added to Liked Songs by Year")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f"{output_dir}/songs_per_year.png", dpi=300, bbox_inches="tight")
        plt.close()

        # 4. Genre evolution over years
        yearly_data = analysis["yearly_data"]
        if yearly_data:
            # Get top 10 genres overall
            top_10_genres = [genre for genre, _ in analysis["genre_counts"].most_common(10)]

            # Create data for line chart
            years = sorted(yearly_data.keys())
            genre_trends = {genre: [] for genre in top_10_genres}

            for year in years:
                year_genres = yearly_data[year]["genres"]
                for genre in top_10_genres:
                    genre_trends[genre].append(year_genres.get(genre, 0))

            plt.figure(figsize=(15, 8))
            for genre in top_10_genres:
                plt.plot(years, genre_trends[genre], marker="o", label=genre)

            plt.xlabel("Year")
            plt.ylabel("Number of Songs")
            plt.title("Genre Trends Over Time (Top 10 Genres)")
            plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.savefig(f"{output_dir}/genre_trends.png", dpi=300, bbox_inches="tight")
            plt.close()

        print(f"Visualizations saved to {output_dir}/ directory")

    def generate_report(self, df: pd.DataFrame, analysis: Dict[str, Any], output_dir: str = "output"):
        """Generate a text report of the analysis."""
        print("\nGenerating text report...")

        report_path = f"{output_dir}/analysis_report.txt"

        with open(report_path, "w", encoding="utf-8") as f:
            f.write("=" * 80 + "\n")
            f.write("SPOTIFY LIKED SONGS ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")

            f.write(f"Total songs analyzed: {analysis['total_songs']}\n")
            f.write(f"Date range: {df['added_at'].min().date()} to {df['added_at'].max().date()}\n\n")

            # Top Genres
            f.write("-" * 80 + "\n")
            f.write("TOP 30 GENRES\n")
            f.write("-" * 80 + "\n")
            for i, (genre, count) in enumerate(analysis["genre_counts"].most_common(30), 1):
                percentage = (count / analysis["total_songs"]) * 100
                f.write(f"{i:2d}. {genre:40s} - {count:4d} songs ({percentage:5.2f}%)\n")

            # Top Artists
            f.write("\n" + "-" * 80 + "\n")
            f.write("TOP 30 ARTISTS\n")
            f.write("-" * 80 + "\n")
            for i, (artist, count) in enumerate(analysis["artist_counts"].most_common(30), 1):
                percentage = (count / analysis["total_songs"]) * 100
                f.write(f"{i:2d}. {artist:40s} - {count:4d} songs ({percentage:5.2f}%)\n")

            # Year by year breakdown
            f.write("\n" + "-" * 80 + "\n")
            f.write("YEAR BY YEAR BREAKDOWN\n")
            f.write("-" * 80 + "\n")

            for year in sorted(analysis["yearly_data"].keys(), reverse=True):
                year_data = analysis["yearly_data"][year]
                f.write(f"\n{year}:\n")
                f.write(f"  Total songs: {year_data['count']}\n")

                f.write(f"  Top 5 genres:\n")
                for genre, count in year_data["genres"].most_common(5):
                    f.write(f"    - {genre}: {count}\n")

                f.write(f"  Top 5 artists:\n")
                for artist, count in year_data["artists"].most_common(5):
                    f.write(f"    - {artist}: {count}\n")

        print(f"Text report saved to {report_path}")

    def save_raw_data(self, df: pd.DataFrame, output_dir: str = "output"):
        """Save raw data to CSV for further analysis."""
        print("\nSaving raw data...")

        # Convert lists to strings for CSV export
        df_export = df.copy()
        df_export["artist_names"] = df_export["artist_names"].apply(lambda x: "; ".join(x))
        df_export["genres"] = df_export["genres"].apply(lambda x: "; ".join(x))
        df_export = df_export.drop("artist_ids", axis=1)

        csv_path = f"{output_dir}/liked_songs_data.csv"
        df_export.to_csv(csv_path, index=False, encoding="utf-8")
        print(f"Raw data saved to {csv_path}")

    def run_analysis(self, recent_years: int = 5):
        """Run complete analysis pipeline."""
        print("Starting Spotify Liked Songs Analysis...")
        print("=" * 80)

        # Fetch data
        liked_songs = self.fetch_liked_songs()
        df = self.extract_track_info(liked_songs)
        df = self.fetch_genres_for_artists(df)

        # Analyze
        analysis = self.analyze_by_year(df, recent_years=recent_years)

        # Generate outputs
        self.create_visualizations(df, analysis)
        self.generate_report(df, analysis)
        self.save_raw_data(df)

        print("\n" + "=" * 80)
        print("Analysis complete!")
        print(f"Check the 'output/' directory for results.")
        print("=" * 80)

    def run_analysis_pre_2020(self):
        """Run analysis specifically for pre-2020 era."""
        print("Starting Spotify Liked Songs Analysis - PRE-2020 ERA!")
        print("=" * 80)

        # Fetch data
        liked_songs = self.fetch_liked_songs()
        df = self.extract_track_info(liked_songs)
        df = self.fetch_genres_for_artists(df)

        # Filter for PRE-2020
        print("\nFiltering for songs added before 2020...")
        pre_2020_df = df[df["year_added"] < 2020].copy()
        
        print(f"Total songs in pre-2020 era: {len(pre_2020_df)}")
        print(f"Date range: {pre_2020_df['added_at'].min().date()} to {pre_2020_df['added_at'].max().date()}")

        if len(pre_2020_df) == 0:
            print("No songs found before 2020!")
            return

        # Analyze all genres
        all_genres = []
        for genres_list in pre_2020_df["genres"]:
            all_genres.extend(genres_list)

        genre_counts = Counter(all_genres)

        # Analyze all artists
        all_artists = []
        for artists_list in pre_2020_df["artist_names"]:
            all_artists.extend(artists_list)

        artist_counts = Counter(all_artists)

        # Year-by-year breakdown
        yearly_data = defaultdict(lambda: {"genres": Counter(), "artists": Counter(), "count": 0})

        for _, row in pre_2020_df.iterrows():
            year = row["year_added"]
            yearly_data[year]["count"] += 1

            for genre in row["genres"]:
                yearly_data[year]["genres"][genre] += 1

            for artist in row["artist_names"]:
                yearly_data[year]["artists"][artist] += 1

        analysis = {
            "recent_df": pre_2020_df,
            "genre_counts": genre_counts,
            "artist_counts": artist_counts,
            "yearly_data": dict(yearly_data),
            "total_songs": len(pre_2020_df),
        }

        # Generate outputs with "pre_2020" prefix
        output_dir = "output/pre_2020"
        os.makedirs(output_dir, exist_ok=True)
        
        self.create_visualizations(pre_2020_df, analysis, output_dir=output_dir)
        self.generate_report(pre_2020_df, analysis, output_dir=output_dir)
        
        # Save pre-2020 specific CSV
        df_export = pre_2020_df.copy()
        df_export["artist_names"] = df_export["artist_names"].apply(lambda x: "; ".join(x))
        df_export["genres"] = df_export["genres"].apply(lambda x: "; ".join(x))
        df_export = df_export.drop("artist_ids", axis=1)
        csv_path = f"{output_dir}/liked_songs_data_pre_2020.csv"
        df_export.to_csv(csv_path, index=False, encoding="utf-8")
        print(f"Raw data saved to {csv_path}")

        print("\n" + "=" * 80)
        print("Pre-2020 Analysis complete!")
        print(f"Check the 'output/pre_2020/' directory for results.")
        print("=" * 80)


if __name__ == "__main__":
    analyzer = SpotifyAnalyzer()
    # Change this to analyze different time periods:
    # analyzer.run_analysis(recent_years=5)  # Last 5 years
    # analyzer.run_analysis(recent_years=100)  # All time
    
    # Let's analyze PRE-2020 specifically!
    analyzer.run_analysis_pre_2020()

