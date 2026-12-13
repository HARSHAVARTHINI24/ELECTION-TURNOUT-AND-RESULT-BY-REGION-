# Election Turnout and Result by Region

A Python and Flask web project for exploring regional voter turnout and illustrative election-result records.

## Features
- Regional turnout overview and summary statistics.
- Filter records by region and election year.
- Compare turnout percentages across regions.
- Responsive dashboard, results table and project information page.

## Technologies
Python, Pandas, Flask, HTML, CSS and CSV.

## Run locally
1. Install Python 3.10+.
2. Extract this ZIP and open a terminal in the project folder.
3. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the website:
   ```bash
   python app.py
   ```
6. Visit http://127.0.0.1:5000

## Project structure
- `app.py` — Flask routes and data aggregation.
- `data/election_data.csv` — synthetic demonstration dataset.
- `templates/` — HTML pages.
- `static/style.css` — website styles.
- `requirements.txt` — Python packages.

## Turnout calculation
Turnout percentage = (Votes cast / Registered voters) × 100.

## Dataset and neutrality note
The bundled CSV is **synthetic fictional sample data** created only to demonstrate data processing, filters and charts. The regional names are generic; the leading-group names are fictional labels. It does not represent actual voters, political parties, candidates, election results or turnout figures. Do not use or cite these values as real election facts.

For a factual academic study, replace the sample file with official election commission data. Record the source, election year, region definitions and any changes in boundaries. Keep the analysis descriptive and neutral; do not infer political preferences or explain causes without evidence.

## GitHub upload
Create a GitHub repository named `election-turnout-result-by-region`, then run these commands from the extracted project directory (replace `YOUR-USERNAME`):
```bash
git init
git add .
git commit -m "Add election turnout regional analysis project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/election-turnout-result-by-region.git
git push -u origin main
```
