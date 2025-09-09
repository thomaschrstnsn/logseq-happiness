import os
import re
import argparse
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
import yaml

def extract_happiness_from_file(file_path):
    """Extract happiness score from a Logseq markdown file's properties."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Look for Logseq property format: property:: value
        patterns = [
            r'^happiness::\s*(\d+)',
            r'^happyness::\s*(\d+)', 
            r'^happy::\s*(\d+)'
        ]
        
        for line in content.split('\n'):
            line = line.strip()
            for pattern in patterns:
                match = re.match(pattern, line, re.IGNORECASE)
                if match:
                    score = int(match.group(1))
                    if 1 <= score <= 6:
                        return score
        
        return None
        
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def parse_date_from_filename(filename):
    """Parse date from YYYY_MM_DD.md format."""
    match = re.match(r'^(\d{4})_(\d{1,2})_(\d{1,2})\.md$', filename)
    if match:
        year, month, day = map(int, match.groups())
        try:
            return datetime(year, month, day).date()
        except ValueError:
            return None
    return None

def collect_happiness_data(directory_path):
    """Collect happiness data from all markdown files."""
    data = []
    path = Path(directory_path)
    
    for file_path in path.glob('**/*.md'):
        # Skip files in bak directories
        if 'bak' in file_path.parts:
            continue
        
        # Parse date from filename
        date = parse_date_from_filename(file_path.name)
        if not date:
            continue
        
        # Extract happiness score
        happiness = extract_happiness_from_file(file_path)
        if happiness is not None:
            data.append({'date': date, 'happiness': happiness})
    
    # Create DataFrame and sort by date
    df = pd.DataFrame(data)
    if not df.empty:
        df = df.sort_values('date').reset_index(drop=True)
    
    return df

def plot_happiness(df):
    """Create a simple line plot of happiness over time."""
    if df.empty:
        print("No data to plot!")
        return
    
    plt.figure(figsize=(12, 6))
    plt.plot(df['date'], df['happiness'], marker='o', linewidth=2)
    plt.title('Happiness Over Time')
    plt.xlabel('Date')
    plt.ylabel('Happiness Score')
    plt.grid(True, alpha=0.3)
    plt.ylim(0.5, 6.5)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    
    # Print summary stats
    print(f"\nSummary:")
    print(f"Total entries: {len(df)}")
    print(f"Average happiness: {df['happiness'].mean():.2f}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")

def main():
    parser = argparse.ArgumentParser(description='Analyze happiness scores from Logseq journal files')
    parser.add_argument('logseq_dir', help='Path to your Logseq directory')
    
    args = parser.parse_args()
    logseq_dir = args.logseq_dir
    
    if not os.path.exists(logseq_dir):
        print(f"Directory not found: {logseq_dir}")
        return
    
    print(f"Analyzing files in: {logseq_dir}")
    df = collect_happiness_data(logseq_dir)
    
    if df.empty:
        print("No happiness data found!")
        print("Make sure files are named YYYY_MM_DD.md and have happiness scores 1-6 in frontmatter")
        return
    
    print(f"Found {len(df)} files with happiness data")
    plot_happiness(df)

if __name__ == "__main__":
    main()