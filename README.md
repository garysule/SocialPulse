# SocialPulse – Social Listening & Insights Dashboard

**Status: Work in progress**

SocialPulse is a Python-based prototype exploring how social listening data can be collected, analysed and presented as business insights. The current version uses a small **synthetic dataset** for a fictional consumer brand, Northstar Coffee.

## Current features

- Load the bundled CSV dataset or upload a CSV with the expected columns.
- Filter mentions by platform, sentiment and date.
- Display mention counts, positive/negative sentiment percentages and engagement.
- Visualise sentiment distribution, mention volume over time, topic frequency and platform comparisons.
- Search the mention explorer and download filtered results.

## Technology

- Python
- Pandas
- Streamlit
- Plotly

## Run locally

Python 3.10+ is recommended.

```bash
git clone https://github.com/garysule/SocialPulse.git
cd SocialPulse
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and start the dashboard:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Dataset format

The sample CSV uses these fields:

| Column | Description |
|---|---|
| `date` | Date of the mention |
| `platform` | Source platform (for example Instagram, Reddit or X) |
| `text` | Mention text |
| `likes` | Likes recorded for the mention |
| `comments` | Comments recorded for the mention |

Uploaded CSV files should provide the same fields.

## Important limitations

- The bundled data is synthetic. The project does not currently collect live social media data.
- Sentiment and topic classification currently use transparent keyword-based rules, not a trained machine-learning model or an LLM.
- Keyword rules can miss context, sarcasm, negation and mixed sentiment.
- Engagement currently reflects the available likes and comments fields; it is not a measure of reach, impressions or unique users.

## Planned improvements

- Improve text analysis and evaluate classification quality.
- Add grounded LLM-generated summaries and business insights.
- Explore permitted external data sources and API integrations.
- Add tests, documentation and further dashboard improvements.

## Project structure

```text
SocialPulse/
├── app.py
├── socialpulse.py
├── sample_mentions.csv
├── insights_report.md
├── requirements.txt
├── README.md
└── .gitignore
```

This is a learning and portfolio project. Features will be documented as they are implemented and tested.
