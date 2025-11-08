#!/bin/bash

echo "Installing Spotify Analyzer Dependencies..."
echo "==========================================="

# Navigate to project directory
cd "$(dirname "$0")"

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Fix SSL certificates (macOS specific)
echo ""
echo "Attempting to fix SSL certificates..."
python -m pip install --upgrade certifi

# Try to install certificates command if it exists
for python_version in /Applications/Python\ 3.*/Install\ Certificates.command; do
    if [ -f "$python_version" ]; then
        echo "Running: $python_version"
        "$python_version"
        break
    fi
done

# Install packages with multiple fallback methods
echo ""
echo "Installing required packages..."

# Method 1: Standard installation
pip install spotipy pandas matplotlib seaborn python-dotenv 2>/dev/null

# If that fails, try with trusted hosts
if [ $? -ne 0 ]; then
    echo "Standard install failed, trying with trusted hosts..."
    pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org \
        spotipy pandas matplotlib seaborn python-dotenv
fi

# If that also fails, try upgrading pip first
if [ $? -ne 0 ]; then
    echo "Upgrading pip and trying again..."
    python -m pip install --upgrade pip --trusted-host pypi.org --trusted-host files.pythonhosted.org
    pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org \
        spotipy pandas matplotlib seaborn python-dotenv
fi

# Create output directory
echo ""
echo "Creating output directory..."
mkdir -p output

# Verify installation
echo ""
echo "Verifying installation..."
python -c "import spotipy, pandas, matplotlib, seaborn, dotenv" 2>/dev/null

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ SUCCESS! All packages installed correctly."
    echo ""
    echo "Next steps:"
    echo "1. Make sure your .env file has your Spotify credentials"
    echo "2. Run: source .venv/bin/activate"
    echo "3. Run: python analyzer.py"
else
    echo ""
    echo "❌ Installation had issues. Please try manually:"
    echo ""
    echo "source .venv/bin/activate"
    echo "pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org spotipy pandas matplotlib seaborn python-dotenv"
fi

echo ""
echo "==========================================="

