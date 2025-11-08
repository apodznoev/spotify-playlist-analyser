#!/bin/bash

# Setup script for Spotify Liked Songs Analyzer

echo "Setting up Spotify Liked Songs Analyzer..."
echo "=========================================="

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip to latest version
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install spotipy pandas matplotlib seaborn python-dotenv

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file..."
    cat > .env << 'EOF'
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
EOF
    echo "✓ Created .env file - Please edit it with your Spotify credentials"
else
    echo "✓ .env file already exists"
fi

# Create output directory
mkdir -p output

echo ""
echo "=========================================="
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit the .env file with your Spotify App credentials"
echo "2. Run: python analyzer.py"
echo "=========================================="

