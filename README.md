# Logseq Happiness Analyzer

A Python tool to analyze and visualize happiness scores from your Logseq journal files.

## Overview

This tool scans your Logseq markdown files (formatted as `YYYY_MM_DD.md`) and extracts happiness scores from properties, then generates a visualization showing your happiness trends over time.

## Features

- Extracts happiness scores from Logseq properties (`happiness::`, `happyness::` (misspelling), or `happy::`)
- Supports scores from 1-6
- Creates a line graph showing happiness over time
- Provides summary statistics (average, total entries, date range)
- Skips backup directories automatically

## Requirements

- Python 3.12+
- Dependencies: matplotlib, pandas

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the analyzer with your Logseq directory path:
```bash
uv run happiness_analyzer.py /path/to/your/logseq/directory
```

Example:
```bash
uv run happiness_analyzer.py /Users/username/logseq.personal/
```

## Logseq File Format

Your journal files should be named `YYYY_MM_DD.md` and include a happiness property:

```markdown
happiness:: 4
- Today was a good day
- Had a nice walk in the park
```

Supported property names:
- `happiness::`
- `happyness::` (supports common misspelling)
- `happy::`

Valid scores: 1-6

## Output

The tool will:
- Display a line graph of your happiness over time
- Print summary statistics including total entries, average happiness, and date range
- Show which files contain happiness data

## Example Output

```
Analyzing files in: /Users/username/logseq.personal/
Found 45 files with happiness data

Summary:
Total entries: 45
Average happiness: 4.12
Date range: 2024-01-01 to 2024-09-09
```