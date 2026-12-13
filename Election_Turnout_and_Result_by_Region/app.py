from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request

BASE = Path(__file__).resolve().parent
DATA_PATH = BASE / "data" / "election_data.csv"
app = Flask(__name__)

def load_data():
    return pd.read_csv(DATA_PATH)

@app.route("/")
def index():
    df = load_data()
    regions = sorted(df["region"].unique().tolist())
    selected = request.args.get("region", "All")
    filtered = df if selected == "All" else df[df["region"] == selected]
    total_votes = int(filtered["votes_cast"].sum())
    registered = int(filtered["registered_voters"].sum())
    turnout = (total_votes / registered * 100) if registered else 0
    summary = {
        "regions": int(filtered["region"].nunique()),
        "registered": registered,
        "votes": total_votes,
        "turnout": round(turnout, 2),
        "elections": int(filtered["election_year"].nunique())
    }
    region_rows = []
    for region, group in filtered.groupby("region"):
        reg = int(group["registered_voters"].sum())
        votes = int(group["votes_cast"].sum())
        region_rows.append({
            "region": region, "registered": reg, "votes": votes,
            "turnout": round(votes / reg * 100, 2) if reg else 0
        })
    years = sorted(filtered["election_year"].unique().tolist())
    chart = []
    for year in years:
        g = filtered[filtered["election_year"] == year]
        r, v = int(g["registered_voters"].sum()), int(g["votes_cast"].sum())
        chart.append({"year": int(year), "turnout": round(v / r * 100, 2) if r else 0})
    return render_template("index.html", summary=summary, regions=regions,
                           selected=selected, rows=region_rows, chart=chart)

@app.route("/results")
def results():
    df = load_data()
    region = request.args.get("region", "All")
    year = request.args.get("year", "All")
    if region != "All": df = df[df.region == region]
    if year != "All": df = df[df.election_year.astype(str) == year]
    years = sorted(pd.read_csv(DATA_PATH)["election_year"].astype(str).unique().tolist())
    regions = sorted(pd.read_csv(DATA_PATH)["region"].unique().tolist())
    records = df.sort_values(["election_year", "region"]).to_dict("records")
    return render_template("results.html", records=records, regions=regions, years=years,
                           selected_region=region, selected_year=year)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
