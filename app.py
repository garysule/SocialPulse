"""
SocialPulse interactive dashboard.
Run: pip install -r requirements.txt && streamlit run app.py
Bundled sample data is synthetic, not live social-platform data.
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from socialpulse import sentiment, TOPICS, tokens

st.set_page_config(page_title="SocialPulse", page_icon="📡", layout="wide")
st.title("📡 SocialPulse")
st.caption("Social Listening & Audience Insights | Demonstration prototype")
st.info("This prototype uses synthetic sample mentions. It does not collect live social data.")

with st.sidebar:
    st.header("Data")
    upload = st.file_uploader("Upload mentions CSV", type=["csv"])
    st.caption("Required columns: date, platform, text, likes, comments")

data = pd.read_csv(upload) if upload else pd.read_csv(Path(__file__).parent / "sample_mentions.csv")
required = {"date", "platform", "text", "likes", "comments"}
missing = required - set(data.columns)
if missing:
    st.error("Missing columns: " + ", ".join(sorted(missing)))
    st.stop()

data["date"] = pd.to_datetime(data["date"], errors="coerce")
data["text"] = data["text"].fillna("").astype(str)
data["platform"] = data["platform"].fillna("Unknown").astype(str)
data["likes"] = pd.to_numeric(data["likes"], errors="coerce").fillna(0)
data["comments"] = pd.to_numeric(data["comments"], errors="coerce").fillna(0)
data["sentiment"] = data["text"].apply(sentiment)
data["engagement"] = data["likes"] + data["comments"]

def topics_for(text):
    words = set(tokens(text))
    return [name for name, keys in TOPICS.items() if words & keys]

data["topics"] = data["text"].apply(topics_for)

with st.sidebar:
    st.header("Filters")
    platforms = sorted(data["platform"].unique())
    selected_platforms = st.multiselect("Platforms", platforms, default=platforms)
    labels = ["Positive", "Neutral", "Negative"]
    selected_labels = st.multiselect("Sentiment", labels, default=labels)
    dmin, dmax = data["date"].min(), data["date"].max()
    if pd.notna(dmin) and pd.notna(dmax):
        date_range = st.date_input("Date range", value=(dmin.date(), dmax.date()),
                                   min_value=dmin.date(), max_value=dmax.date())
    else:
        date_range = None

view = data[data.platform.isin(selected_platforms) & data.sentiment.isin(selected_labels)].copy()
if date_range and len(date_range) == 2:
    view = view[view.date.dt.date.between(date_range[0], date_range[1])]
if view.empty:
    st.warning("No mentions match these filters.")
    st.stop()

a, b, c, d = st.columns(4)
a.metric("Total mentions", f"{len(view):,}")
b.metric("Positive", f"{(view.sentiment.eq('Positive').mean()*100):.1f}%")
c.metric("Negative", f"{(view.sentiment.eq('Negative').mean()*100):.1f}%")
d.metric("Engagement", f"{int(view.engagement.sum()):,}")

left, right = st.columns(2)
with left:
    st.subheader("Sentiment distribution")
    counts = view.sentiment.value_counts().reindex(labels, fill_value=0).rename_axis("Sentiment").reset_index(name="Mentions")
    st.plotly_chart(px.pie(counts, names="Sentiment", values="Mentions", hole=.5), use_container_width=True)
with right:
    st.subheader("Mentions over time")
    daily = view.dropna(subset=["date"]).groupby(view.date.dt.date).size().rename("Mentions").reset_index()
    daily.columns = ["Date", "Mentions"]
    st.plotly_chart(px.line(daily, x="Date", y="Mentions", markers=True), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Discussion themes")
    topic_counts = {}
    for names in view.topics:
        for name in names:
            topic_counts[name] = topic_counts.get(name, 0) + 1
    if topic_counts:
        td = pd.DataFrame([{"Topic": k, "Mentions": v} for k, v in topic_counts.items()])
        st.plotly_chart(px.bar(td.sort_values("Mentions"), x="Mentions", y="Topic", orientation="h"), use_container_width=True)
    else:
        st.write("No topic matches.")
with right:
    st.subheader("Platform comparison")
    platform_data = view.groupby("platform").agg(Mentions=("text", "count"), Engagement=("engagement", "sum")).reset_index()
    st.plotly_chart(px.bar(platform_data, x="platform", y="Mentions", hover_data=["Engagement"]), use_container_width=True)

st.subheader("Mention explorer")
query = st.text_input("Search mention text")
shown = view[view.text.str.contains(query, case=False, na=False)] if query else view
cols = ["date", "platform", "sentiment", "text", "likes", "comments"]
st.dataframe(shown[cols].sort_values("date", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download filtered mentions", shown[cols].to_csv(index=False).encode(),
                   "socialpulse_filtered_mentions.csv", "text/csv")
st.caption("Keyword-based sentiment is a baseline and may miss sarcasm, context and complex negation. Review source mentions before acting.")
