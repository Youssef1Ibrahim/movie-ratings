"""Movie rating predictor. Run with:  streamlit run app.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_predict, KFold
from streamlit.runtime import exists

# If started with plain "python app.py" (or VS Code's Run button), restart in Streamlit
if __name__ == "__main__" and not exists():
    from streamlit.web import cli
    sys.argv = ["streamlit", "run", __file__,
                "--theme.base=dark", "--theme.primaryColor=#F2C14E",
                "--theme.backgroundColor=#14282B",
                "--theme.secondaryBackgroundColor=#1F3A3E"]
    sys.exit(cli.main())

LOCAL = "data/cleaning/movies_clean.csv"
REMOTE = "https://raw.githubusercontent.com/Youssef1Ibrahim/movie-ratings/HEAD/" + LOCAL
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# Each scenario only uses what you would really know at that moment
PITCH = ["budget", "runtime", "english"]
TRAILER = PITCH + ["release_month", "popularity"]
CINEMA = TRAILER + ["revenue", "vote_count"]
SCENARIOS = {
    "Script pitch": (PITCH, "Only the idea: genres, budget, length and language."),
    "Trailer week": (TRAILER, "The trailer is out, so buzz and release month are known."),
    "First month in cinemas": (CINEMA, "Audiences have voted and money is coming in."),
}


@st.cache_data
def load_data():
    here = Path(__file__).parent
    paths = [here / "movies_clean.csv", here / LOCAL, here.parent / LOCAL]
    df = pd.read_csv(next((p for p in paths if p.exists()), REMOTE))
    df = df[df["vote_count"] >= 10].dropna(subset=["genres", "vote_average"]).copy()
    df["english"] = (df["original_language"] == "en").astype(int)
    for col in ["budget", "revenue", "runtime"]:   # 0 means "missing" here
        df[col] = df[col].replace(0, np.nan)
        df[col] = df[col].fillna(df[col].median())
    df["release_month"] = df["release_month"].fillna(df["release_month"].median())
    genres = df["genres"].str.get_dummies("|")
    return pd.concat([df, genres], axis=1), list(genres.columns)


@st.cache_resource(show_spinner="Training the model...")
def train(scenario):
    df, genres = load_data()
    X, y = df[SCENARIOS[scenario][0] + genres], df["vote_average"]
    model = RandomForestRegressor(n_estimators=200, min_samples_leaf=3,
                                  random_state=42, n_jobs=-1)
    pred = cross_val_predict(model, X, y, cv=KFold(5, shuffle=True, random_state=42))
    mae = float(np.mean(np.abs(y - pred)))
    r2 = float(1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2))
    return model.fit(X, y), list(X.columns), mae, r2


st.set_page_config(page_title="Box Office Booth", page_icon="🎟️", layout="wide")
st.markdown("""<style>
.ticket{background:#F2C14E;color:#14282B;border-radius:6px;padding:28px;text-align:center;
 border-left:12px dotted #14282B;border-right:12px dotted #14282B}
.ticket .score{font:800 88px/1 Georgia,serif}
.ticket .verdict{font-size:22px;margin-top:8px}
</style>""", unsafe_allow_html=True)

df, all_genres = load_data()

st.title("🎟️ Box Office Booth")
st.write("Guess a film's audience score at three points in its life.")

left, right = st.columns([3, 2], gap="large")

with left:
    scenario = st.segmented_control("When are you predicting?", list(SCENARIOS),
                                    default="Script pitch") or "Script pitch"
    st.caption(SCENARIOS[scenario][1])

    genres = st.pills("Genres", all_genres, selection_mode="multi", default=["Drama"])
    runtime = st.slider("Runtime (minutes)", 60, 220, 110)
    budget = st.number_input("Budget (million $)", 0.1, 400.0, 30.0, step=5.0)
    english = st.toggle("English-language film", value=True)
    values = {"runtime": runtime, "budget": budget * 1e6, "english": int(english)}

    if scenario != "Script pitch":
        month = st.select_slider("Release month", MONTHS, value="Jul")
        values["release_month"] = MONTHS.index(month) + 1
        values["popularity"] = st.slider("Buzz (TMDB popularity)", 0.0, 200.0, 20.0)

    if scenario == "First month in cinemas":
        a, b = st.columns(2)
        values["revenue"] = a.number_input("Revenue so far (million $)", 0.0, 3000.0, 60.0) * 1e6
        values["vote_count"] = b.number_input("Votes so far", 10, 15000, 500, step=50)

with right:
    model, cols, mae, r2 = train(scenario)
    row = pd.DataFrame([{c: values.get(c, int(c in genres)) for c in cols}])
    score = float(model.predict(row)[0])
    verdict = ("Crowd favourite" if score >= 7 else
               "Worth a ticket" if score >= 6 else
               "Mixed reactions" if score >= 5 else "Tough crowd")
    beats = (df["vote_average"] < score).mean() * 100

    st.markdown(f'<div class="ticket"><div>Predicted score out of 10</div>'
                f'<div class="score">{score:.1f}</div>'
                f'<div class="verdict">{verdict}</div></div>', unsafe_allow_html=True)
    st.write(f"Higher than **{beats:.0f}%** of the films in the data.")
    st.write(f"Typical error: **±{mae:.2f}** points. Variation explained (R²): **{r2:.0%}**.")
    if not genres:
        st.info("Pick at least one genre for a more meaningful guess.")
