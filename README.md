<h1 align="center"> Movie Ratings Prediction & Insights</h1>


<p align="center">
  <img src="https://img.shields.io/badge/PYTHON-3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PANDAS-DATA%20WRANGLING-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NUMPY-NUMERICAL-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/SCIPY-STATISTICS-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy">
  <img src="https://img.shields.io/badge/JUPYTER-NOTEBOOK-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter">
</p>
<p align="center">
  <img src="https://img.shields.io/badge/DATA%20CLEANING-DONE-2ea44f?style=flat-square" alt="Data cleaning done">
  <img src="https://img.shields.io/badge/EDA-DONE-2ea44f?style=flat-square" alt="EDA done">
  <img src="https://img.shields.io/badge/FEATURE%20ENGINEERING-DONE-2ea44f?style=flat-square" alt="Feature engineering done">
  <img src="https://img.shields.io/badge/HYPOTHESIS%20TESTING-DONE-2ea44f?style=flat-square" alt="Hypothesis testing done">
  <img src="https://img.shields.io/badge/PCA-DONE-2ea44f?style=flat-square" alt="PCA done">
  <img src="https://img.shields.io/badge/LICENSE-MIT-blue?style=flat-square" alt="MIT license">
</p>

---

##  Overview

This project analyzes the variables that influence **movie ratings and revenue**. It is a team project for the **Data Analysis** course and follows the full data analysis workflow: data wrangling, exploratory data analysis (EDA), feature engineering and selection, probability analysis, statistical hypothesis testing and dimensionality reduction with PCA.

The dataset is the public **TMDB 5000 Movie Dataset**. It joins movie metadata (budget, revenue, genres, release date, votes) with cast and crew information for **4,803 films**.

**Project goal:** find out which factors (genre, runtime, budget, release date, cast, director, popularity) are linked to higher ratings and higher revenue, and support each insight with a visualization and a statistical test.

**Current status:** the analysis pipeline is complete. Every stage below has a notebook with its outputs saved. What is left is the final report and presentation.

---

## 🗺️ Project Roadmap

The project follows the six roles required by the course. Each role hands a clean, documented result to the next one.

| # | Stage | Course role | Main tasks | Notebook | Status |
|---|-------|-------------|------------|----------|--------|
| 1 | **Data Acquisition & Cleaning** | Data Acquisition & Cleaning | Load and merge the files, handle missing values and impossible zeros, fix budgets and release dates, flatten JSON columns | `movie_cleaning.ipynb` | ✅ Done |
| 2 | **Feature Engineering** | Feature Engineering & Selection | Extract year and month, encode the 20 genres as 0/1 columns | `extraction.ipynb` | ✅ Done |
| 3 | **Exploratory Data Analysis & Visualization** | EDA & Visualization | Distributions, categorical columns, trends over time, correlations, genre / director / actor analysis | `EDA.ipynb` | ✅ Done |
| 4 | **Feature Selection** | Feature Engineering & Selection | Keep the numeric features that move with `vote_average` | `selection.ipynb` | ✅ Done |
| 5 | **Statistical Modeling & Hypothesis Testing** | Statistical Modeling & Hypothesis Testing | t-tests and Mann-Whitney between genres and budget groups, Chi-square for Drama vs high rating | `testing.ipynb` | ✅ Done |
| 6 | **Probability & Distributions** | Statistical Modeling & Hypothesis Testing | Conditional probabilities, Bayes, independence check, normal / lognormal / Poisson / binomial fits | `Probability_ .ipynb` | ✅ Done |
| 7 | **PCA & Insight Visualization** | PCA & Insight Visualization | PCA on the genre profiles, cosine similarity between genres, cumulative explained variance | `movie_pca (1).ipynb` | ✅ Done |
| 8 | **Documentation & Presentation** | Documentation & Presentation | Final report and slides | — | ⬜ Next |

```mermaid
flowchart LR
    A[Raw TMDB files] --> B[1. Cleaning]
    B --> C[2. Feature engineering]
    C --> D[3. EDA]
    C --> E[4. Feature selection]
    C --> F[5. Hypothesis testing]
    C --> G[6. Probability]
    C --> H[7. PCA]
    D --> I[8. Report and presentation]

```

---

## 🧱 Dataset

| File | Rows | Columns | Content |
|------|------|---------|---------|
| `data/raw/tmdb_5000_movies.csv` | 4,803 | 20 | Budget, revenue, genres, keywords, release date, runtime, votes, popularity, companies, countries, languages |
| `data/raw/tmdb_5000_credits.csv` | 4,803 | 4 | Full cast and crew for each movie (stored as JSON text) |

The two files are joined on the movie id (`id` in movies, `movie_id` in credits). All 4,803 ids match and none is repeated, so a normal left merge loses no rows.

**Source:** [TMDB 5000 Movie Dataset on Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata), built from [The Movie Database (TMDB)](https://www.themoviedb.org/). The files in `data/raw/` are the original files and were **not modified**.

---

## 📁 Repository Structure

```text
movie-ratings/
├── data/
│   ├── raw/                          # Original Kaggle files, not modified
│   │   ├── tmdb_5000_movies.csv
│   │   └── tmdb_5000_credits.csv
│   └── cleaning/
│       └── movies_clean.csv          # Clean dataset (4,741 rows x 22 columns)
├── notebooks/
│   ├── movie_cleaning.ipynb          # Stage 1: data understanding and cleaning
│   ├── extraction.ipynb              # Stage 2: year, month and genre columns
│   ├── EDA.ipynb                     # Stage 3: exploratory analysis
│   ├── selection.ipynb               # Stage 4: feature selection
│   ├── testing.ipynb                 # Stage 5: hypothesis tests
│   ├── Probability_ .ipynb           # Stage 6: probabilities and distributions
│   └── movie_pca (1).ipynb           # Stage 7: PCA on the genre profiles
├── docs/                             # Report and presentation go here
├── requirements.txt
├── LICENSE
└── README.md
```

The notebooks also write their own output folders when they run: `data/features/` (stages 2 and 4), `data/testing/` (stage 5) and `data/probability/` (stage 6). Those folders are generated, so they are not committed.

---

## 🧹 Stage 1: Data Understanding & Cleaning

Notebook: [`notebooks/movie_cleaning.ipynb`](notebooks/movie_cleaning.ipynb)

### Result in numbers

| | Rows | Columns |
|---|-----:|--------:|
| After merging movies and credits | 4,803 | 22 |
| **After cleaning (final)** | **4,741** | **22** |

62 rows were removed, all of them movies with `vote_count = 0`, so they had no rating information to analyze. No rows were lost in the merge.

### What was done

1. **Merged** movies and credits on the movie id and checked that there are no duplicated ids.
2. **Checked duplicates:** three titles repeat (`Batman`, `Out of the Blue`, `The Host`), but they have different ids and different release dates (remakes), so they were kept. There are no duplicated `title` + `release_date` pairs in the final file.
3. **Dropped columns:** `homepage` (3,091 missing) and `tagline` (844 missing), plus the duplicated `title` and the raw `cast` and `crew` columns, which were replaced by `top_cast` and `director`.
4. **Handled impossible zeros:** a budget, revenue or runtime of 0 means "unknown". Budget had 1,037 zeros, revenue 1,427, runtime 35. They were replaced by missing values. `runtime` was then filled with the median (104 minutes). `budget` and `revenue` were **not** filled, to avoid inventing data.
5. **Fixed types and dates:** `release_date` converted to a real date, with `release_year` and `release_month` extracted from it.
6. **Flattened JSON columns** (`genres`, `keywords`, `production_companies`, `production_countries`, `spoken_languages`) into simple `A|B|C` text. Created `top_cast` (first 3 different actors) and `director`.
7. **Cleaned text:** removed extra and non-breaking spaces and line breaks, removed empty items inside the `|` lists, and turned empty text into real missing values.
8. **Validated the saved file:** shape, no duplicated ids, `release_year` and `release_month` match `release_date`, no negative numbers, no empty or padded items in the `|` columns, no duplicated `title` + `release_date`.

### Missing values in the clean file

| Column | Missing | Share |
|--------|--------:|------:|
| `revenue` | 1,367 | 28.8% |
| `budget` | 986 | 20.8% |
| `keywords` | 371 | 7.8% |
| `production_companies` | 313 | 6.6% |
| `production_countries` | 147 | 3.1% |
| `spoken_languages` | 66 | 1.4% |
| `top_cast` | 25 | 0.5% |
| `director` | 17 | 0.4% |
| `genres` | 14 | 0.3% |
| `overview` | 3 | 0.1% |

`budget` and `revenue` are left empty on purpose. Filling 20-29% of a money column with an invented number would mislead every later analysis, so the money analysis is limited to the movies that report these values.

---

## 🛠️ Stage 2: Feature Engineering

Notebook: [`notebooks/extraction.ipynb`](notebooks/extraction.ipynb)

Input `data/cleaning/movies_clean.csv` → output `data/features/movies_extraction.csv`, **4,741 rows × 41 columns**.

- `release_year` and `release_month` taken out of `release_date`.
- The 20 TMDB genres turned into 20 columns of 0 and 1, so a movie can be tagged with more than one genre.
- The raw `genres` text column is dropped after encoding.

Movies per genre in the encoded file: Drama 2,275, Comedy 1,709, Thriller 1,265, Action 1,149, Romance 891, Adventure 790, Crime 691, Science Fiction 534, Horror 513, Family 510, Fantasy 424, Mystery 345, Animation 234, History 197, Music 183, War 144, Documentary 103, Western 79, Foreign 34, TV Movie 8. Only 14 movies have no genre at all.

---

## 📊 Stage 3: Exploratory Data Analysis

Notebook: [`notebooks/EDA.ipynb`](notebooks/EDA.ipynb)

### Distributions

- `vote_average` is centred around **6.2** (mean 6.17, median 6.2) and narrow: standard deviation 0.98, most movies between 5.6 and 6.8. It is slightly left-skewed (-0.70).
- `runtime` centres on **104 minutes** with a long right tail (skew 1.83); 43 movies run over 180 minutes.
- `vote_count`, `popularity`, `budget` and `revenue` are strongly right-skewed (skew 3.80 and 9.72 for votes and popularity), so they are plotted on a log scale. The median movie has 242 votes while the mean is 699.

### Missing data is not random

| Group | Movies | Mean rating | Median votes |
|-------|-------:|------------:|-------------:|
| Budget reported | 3,727 | 6.25 | 373 |
| Budget missing | 1,014 | 5.90 | 31.5 |
| Revenue reported | 3,352 | 6.31 | 444 |
| Revenue missing | 1,389 | 5.83 | 37 |

Movies without budget or revenue are mostly small, little-known films. Any money conclusion describes only the movies that report these values.

### What relates to the rating

Spearman correlations with `vote_average`:

| Variable | Correlation |
|----------|------------:|
| `runtime` | 0.38 |
| `vote_count` | 0.36 |
| `popularity` | 0.33 |
| `release_year` | -0.16 |
| `revenue` | 0.12 |
| `budget` | -0.08 |

Budget and revenue barely move with the rating, while `popularity` and `vote_count` are almost the same variable (0.96 with each other), so they should not both go into a model.

### Genres, money and time

- Highest rated genres: History 6.72, War 6.71, Documentary 6.66, Drama 6.45. Lowest: Horror 5.69, Comedy 5.99, Action and Science Fiction 6.02. Overall mean 6.17.
- Money follows a different order: Animation has the highest median revenue (about $192M) and budget ($70M), then Adventure, Fantasy and Family. The best-rated genres earn much less.
- Average rating falls by decade, from about 7.0 in the 1950s to 6.03 in the 2010s, but the old decades hold only a few famous films, so this is not evidence that films got worse.
- September has the most releases (581); average rating by month runs from 5.94 in January to 6.42 in December.
- Directors with 5+ movies: Christopher Nolan 7.80, Quentin Tarantino 7.78, Stanley Kubrick 7.68. Directors with more movies in the data average higher ratings (5.87 for a single movie, 6.56 for 11+).
- Actors with 10+ top-billed roles: Leonardo DiCaprio 7.17, Ian McKellen 7.07, Tom Hanks 7.05.

---

## 🎯 Stage 4: Feature Selection

Notebook: [`notebooks/selection.ipynb`](notebooks/selection.ipynb)

Input `movies_extraction.csv` → output `data/features/movies_selected.csv`, **4,741 rows × 18 columns**.

- 28 numeric columns taken (the id is not a feature).
- Correlation of each column with `vote_average` computed, sorted by absolute value.
- The 17 columns with |correlation| ≥ 0.05 kept; 10 dropped: Animation, Family, Western, Romance, Fantasy, TV Movie, Mystery, Foreign, Adventure, `budget`.

The strongest features are `runtime` (0.357), `vote_count` (0.340), `popularity` (0.283), Drama (0.274), `release_year` (-0.196), `revenue` (0.181), Horror (-0.171) and Comedy (-0.139).

---

## 🧪 Stage 5: Hypothesis Testing

Notebook: [`notebooks/testing.ipynb`](notebooks/testing.ipynb)

Every genre test uses **single-genre movies only**, so no movie sits in both groups and the samples stay independent. Each test reports a Shapiro-Wilk normality check, a Levene variance check, a Welch t-test, a Mann-Whitney U test, Cohen's d and a 95% confidence interval.

| # | Test | Groups (n) | Means | p (Welch) | Effect size |
|---|------|-----------|-------|----------:|------------:|
| 1 | Action vs Drama, rating | 813 / 1,939 | 5.93 vs 6.49 | < 0.001 | d = -0.64 |
| 2 | Comedy vs Horror, rating | 1,633 / 437 | 6.00 vs 5.66 | < 0.001 | d = 0.36 |
| 3 | Action vs Drama, log revenue | 693 / 1,278 | 18.15 vs 16.93 | < 0.001 | d = 0.59 |
| 4 | High vs low budget, rating | 1,867 / 1,888 | 6.19 vs 6.29 | 0.0007 | d = -0.11 |
| 5 | Chi-square: Drama vs high rating | 4,741 | 62% vs 38% | < 0.001 | Cramér's V = 0.25 |

What the tests say:

- Drama movies are rated significantly higher than Action movies (6.49 vs 5.93).
- Comedy is rated significantly higher than Horror (6.00 vs 5.66).
- Action movies earn significantly more than Drama: the mean log revenue is 1.23 higher, which is roughly **3.4 times** the revenue.
- High-budget movies are rated slightly *lower* than low-budget ones (6.19 vs 6.29). The difference is statistically significant but the effect is tiny (d = -0.11), so budget has little practical influence on rating.
- Being a Drama and having an above-median rating are related (chi-square = 285.2, p < 0.001).

Results are saved to `data/testing/test_results.csv` and the plots to `data/testing/plots/`.

---

## 🎲 Stage 6: Probability & Distributions

Notebook: [`notebooks/Probability_ .ipynb`](notebooks/Probability_ .ipynb)

Events used: a **good** movie has `vote_average` ≥ 7 (and at least 50 votes, 3,652 movies); a **profitable** movie earns at least twice its budget (3,209 movies with both values).

### Base probabilities

| Event | Probability | 95% interval |
|-------|------------:|--------------|
| P(good) | 23.5% | 22.1% - 24.9% |
| P(profitable, revenue ≥ 2x budget) | 56.2% | 54.5% - 57.9% |
| P(revenue > budget) | 75.8% | 74.3% - 77.2% |

### P(good | group)

| Group | P(good) | Lift |
|-------|--------:|-----:|
| Documentary (n=36) | 61.1% | 2.60 |
| War (n=112) | 50.0% | 2.13 |
| History (n=152) | 44.7% | 1.90 |
| Drama (n=1,660) | 34.5% | 1.47 |
| Comedy (n=1,310) | 14.4% | 0.61 |
| Horror (n=430) | 8.6% | 0.37 |

Runtime is the strongest single factor: 13.1% of movies under 90 minutes are good, against **55.7%** of movies over 130 minutes. Release period matters too (64.4% good before 1980, about 19% in the 2000s and 2010s), and budget goes the opposite way from intuition: the cheapest quarter of movies has the highest chance of a good rating (33.4%) and the two most expensive quarters are near 19%.

### Money

Horror is the most profitable genre (67.2%) while being the worst rated, because horror is cheap to make. History (46.9%) and Western (47.4%) are the least profitable. A good movie is still profitable more often than a weak one: 76.4% against 53.0%.

### Bayes

P(Drama | good) = P(good | Drama) · P(Drama) / P(good) = 0.666, and counting the good movies directly gives the same 0.666. Drama is 45.5% of all movies but 66.6% of the good ones. Horror falls from 11.8% of all movies to 4.3% of the good ones.

### Distribution fits

- **Rating vs normal:** fitted mean 6.31, standard deviation 0.84. Close in the middle (P(rating < 5) 5.9% model vs 5.8% real), but the model gives 20.7% for 7+ against a real 23.5%. KS D = 0.042.
- **Budget and revenue vs lognormal:** the log values are much closer to a bell, but the fit still overestimates blockbusters badly (model says 4.2% of movies earn over $1B, the real figure is 0.6%). KS D = 0.096 for budget, 0.077 for revenue.
- **Releases per month vs Poisson:** 17.4 releases per month on average, but the variance is 33, almost double the mean (dispersion 1.90). Almost all of it comes from September (28.1 releases against 16.4 for other months); without September the dispersion falls to 1.18 and a Chi-square goodness of fit passes (p = 0.28, against p = 0.004 for all months).
- **Binomial:** 10 random Drama movies give about 3.5 good ones (73% chance of at least 3); 10 random Horror movies give 0.86 on average, with a 41% chance that none is good.

---

## 🧭 Stage 7: PCA & Insight Visualization

Notebook: [`notebooks/movie_pca (1).ipynb`](notebooks/movie_pca (1).ipynb)

The genre matrix (4,727 movies × 20 genres) is transposed into a genre profile (20 genres × 4,727 movies), so each genre is one point in the space of the movies it appears in. PCA then places the genres in two dimensions.

- The first two components explain **38.71%** of the variance (PC1 21.98%, PC2 16.73%).
- **8 components** are needed to reach 80% (81.15% at that point).
- An L2-normalised version of the same matrix explains 20.95%, which shows how much the result depends on the preprocessing choice.

Cosine similarity between genre profiles confirms the closest pairs: Animation-Family 0.564, Action-Adventure 0.488, Action-Thriller 0.453, Crime-Thriller 0.442, Drama-Romance 0.423, Comedy-Romance 0.391, Mystery-Thriller 0.362, History-War 0.350.

---

## 🗂️ Data Dictionary (`data/cleaning/movies_clean.csv`, 4,741 rows × 22 columns)

| Column | Type | Description |
|--------|------|-------------|
| `id` | int | TMDB movie id (unique) |
| `title`, `original_title` | text | Movie title and original-language title |
| `overview` | text | Short plot description |
| `release_date` | date | Release date, saved as `YYYY-MM-DD` |
| `release_year`, `release_month` | int | Extracted from `release_date` |
| `runtime` | int | Duration in minutes (zeros replaced by the median) |
| `budget`, `revenue` | float | Dollars, missing when unknown |
| `popularity` | float | TMDB popularity score |
| `vote_average`, `vote_count` | float, int | Average rating (0 to 10) and number of votes |
| `genres`, `keywords` | text | `A\|B\|C` lists |
| `production_companies`, `production_countries`, `spoken_languages` | text | `A\|B\|C` lists |
| `original_language`, `status` | text | Language code and release status |
| `top_cast` | text | First 3 different actors |
| `director` | text | Director name |

Read the file with dates parsed and split the `|` lists before using them:

```python
import pandas as pd

movies = pd.read_csv("data/cleaning/movies_clean.csv", parse_dates=["release_date"])
movies["genre_list"] = movies["genres"].str.split("|")
```

---

##  How to Run

```bash
# 1. Clone the repository
git clone https://github.com/Youssef1Ibrahim/movie-ratings.git
cd movie-ratings

# 2. Install the requirements
pip install -r requirements.txt

# 3. Open the notebooks and run them in this order
jupyter notebook
```

Run order matters: `movie_cleaning.ipynb` → `extraction.ipynb` → then `EDA.ipynb`, `selection.ipynb`, `testing.ipynb`, `Probability_ .ipynb` → finally `movie_pca (1).ipynb`.

`movie_cleaning.ipynb` reads `data/raw/` and writes `data/cleaning/movies_clean.csv`. `extraction.ipynb` reads that file and writes `data/features/movies_extraction.csv`, which the next three notebooks read. `selection.ipynb` writes `movies_selected.csv`, `testing.ipynb` writes `data/testing/`, `Probability_ .ipynb` writes `data/probability/`, and the PCA notebook reads `movies_clean.csv` directly.

In Google Colab, open a notebook, clone the repo in the first cell (`!git clone https://github.com/Youssef1Ibrahim/movie-ratings.git`) and work from the `notebooks/` folder, because every path in the notebooks is relative (`../data/...`).

---

## ⚠️ Known Limitations

- **Missing budget and revenue** (986 and 1,367 rows) and the movies that report them are not a random sample: they are the better-known films. Money conclusions apply to that group only.
- **Suspicious small amounts:** about 28 budgets and 22 revenues are under $1,000, which is probably an error in the source, but the true values are unknown. They are excluded from the money analysis (values under $1,000 are treated as missing there).
- **Genres overlap:** a movie carries 2.56 genres on average, so genre groups are not independent. The hypothesis tests avoid this by using single-genre movies, but the descriptive genre averages do not.
- **Small genres:** TV Movie (8 movies), Foreign (34), Western (79) and Documentary (103) give wide confidence intervals and unstable averages.
- **Rating bias:** ratings come from TMDB users, not from a controlled sample, and movies with few votes have unstable averages. `vote_average` is also truncated at 10, which limits how well any distribution fits.
- **Snapshot data:** popularity and vote counts are a snapshot from when the dataset was collected, and the dataset stops in 2017 (1 movie) so the last year is incomplete.
- **Cast and crew are reduced** to the first 3 actors and the director.
- **Correlation is not causation:** the link between runtime and rating can be explained by genre (Drama films are both longer and better rated), which the EDA shows and no test here rules out.

---

##  Credits

- Dataset: [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) on Kaggle. Data originally from [The Movie Database (TMDB)](https://www.themoviedb.org/). Check the Kaggle and TMDB pages for the terms of use of the data.
- Course: Data Analysis.

## 📄 License

The code and documentation in this repository are released under the [MIT License](LICENSE). The dataset in `data/raw/` belongs to its original owners and is not covered by this license.

---

##  Team and Roles

| # | Stage | Notebook | Member |
|---|-------|----------|--------|
| 1 | Data Acquisition & Cleaning | `movie_cleaning.ipynb` | Nader Mostafa |
| 2 | Feature Engineering | `extraction.ipynb` | Youssef Ibrahim |
| 3 | Exploratory Data Analysis & Visualization | `EDA.ipynb` | Nada Ahmed |
| 4 | Feature Selection | `selection.ipynb` | Yousef Ehab |
| 5 | Statistical Modeling & Hypothesis Testing | `testing.ipynb` | Hana Mohamed |
| 6 | Probability & Distributions | `Probability_ .ipynb` | Naja Mahmoud |
| 7 | PCA & Insight Visualization | `movie_pca (1).ipynb` | Hana Hammam |

Documentation and presentation (the last stage in the roadmap) is shared across the team.
