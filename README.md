# AI-Powered Content Gap Analyzer

A Python automation pipeline that scrapes competitor blog content, analyzes it with Claude AI, and exports a structured content strategy report to Excel.

Built for digital marketers and freelancers who need fast, repeatable competitive content research.

---

## What It Does

1. **Scrapes** blog post titles and URLs from any multi-page website
2. **Analyzes** content gaps between a client and competitors using the Anthropic Claude API
3. **Exports** a formatted, multi-tab Excel report ready to share with clients

---

## Pipeline

```
scraper.py → [client_blog.csv + competitor_blog.csv]
     ↓
analyze.py → [books_analyzed.csv]
     ↓
content_analyzer.py → [content_gap_report.txt]
     ↓
report.py → [branded Excel report]
```

---

## Project Structure

```
python-scraper/
├── scraper.py            ← Multi-page scraper with CLI flags
├── analyze.py            ← Pandas data analysis
├── content_analyzer.py   ← Claude AI content gap analysis
├── report.py             ← Branded Excel report generator
├── .env                  ← API keys (never committed)
├── .gitignore
└── README.md
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| `requests` + `BeautifulSoup4` | HTML scraping |
| `pandas` | Data cleaning and analysis |
| `openpyxl` | Excel report generation |
| `anthropic` | Claude AI API (content analysis) |
| `argparse` | CLI configuration |
| `python-dotenv` | Environment variable management |

---

## Setup

**1. Clone the repo and install dependencies:**
```bash
pip install requests beautifulsoup4 pandas openpyxl anthropic python-dotenv
```

**2. Create a `.env` file in the project root:**
```
ANTHROPIC_API_KEY=your-key-here
```

**3. Add `.env` to `.gitignore`:**
```
.env
```

---

## Usage

### Scraper
```bash
# Basic — scrapes 3 pages
python scraper.py

# Custom options
python scraper.py --pages 5 --keyword "marketing" --output results.csv
```

**CLI flags:**

| Flag | Type | Default | Description |
|---|---|---|---|
| `--pages` | int | 3 | Number of pages to scrape |
| `--keyword` | str | None | Filter titles by keyword |
| `--output` | str | auto-timestamped | Output CSV filename |

### Content Analyzer
```python
# In content_analyzer.py, swap the title lists for your CSVs:
client_titles = load_titles_from_csv("client_blog.csv")
competitor_titles = load_titles_from_csv("competitor_blog.csv")
```

```bash
python content_analyzer.py
```

### Report Generator
```bash
python report.py
```

Outputs a branded `.xlsx` file with tabs: Summary, Ratings Breakdown, Avg Price by Rating, Top 5, Five Star Books, All Books.

---

## AI Analysis Output

The content analyzer returns four structured sections:

1. **Topics Competitor Covers That Client Doesn't** — specific gap areas
2. **Content Opportunities** — 5 ready-to-use blog post titles
3. **Positioning Differences** — brand voice and strategy comparison
4. **Quick Wins** — 3 immediate actions to close the gap

---

## Key Concepts Demonstrated

- Multi-page web scraping with pagination
- CLI tooling with `argparse`
- Data cleaning with regex (defensive encoding handling)
- `groupby` aggregations and summary statistics with pandas
- Prompt engineering for structured AI output
- Multi-tab Excel generation with custom styling
- Environment variable management with `.env`

---

## Error Prevention

- Always run scripts from the project root directory
- Ensure your `.env` file has no spaces around the `=` sign
- The scraper includes a `User-Agent` header to reduce blocking
- Price/numeric columns are cleaned with `[^0-9.]` regex to handle encoding issues
- CSV files are read and written with `encoding="utf-8"` throughout

---

## License

MIT
