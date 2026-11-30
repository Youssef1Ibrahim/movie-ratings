# Movie Ratings Analysis

Data analysis project on the TMDB 5000 movies dataset. We look at what affects a movie's rating (vote_average): budget, revenue, release date, genres and runtime.

## Data
`data/raw/tmdb.csv` is the TMDB 5000 movies file (4803 movies, 20 columns). Source: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

The cleaned version goes in `data/processed/movies_clean.csv`.

## Structure
```
movie-ratings/
├── README.md
├── data/
│   ├── raw/tmdb.csv
│   └── processed/
│       ├── movies_clean.csv
│       └── movies_features.csv
├── notebooks/
│   ├── 1_cleaning.ipynb
│   ├── 2_eda.ipynb
│   ├── 3_feature_engineering.ipynb
│   ├── 4_feature_selection.ipynb
│   ├── 5_probability.ipynb
│   ├── 6_tests.ipynb
│   └── 7_pca.ipynb
└── docs/
    └── presentation.pptx
```

## Parts
| # | Notebook | What it covers |
|---|----------|----------------|
| 1 | 1_cleaning | load the data, zeros as missing, missing values, duplicates, dates. Saves movies_clean.csv |
| 2 | 2_eda | distributions, budget vs revenue, movies per year, correlation heatmap |
| 3 | 3_feature_engineering | year, month, profit, budget groups, genres as columns. Saves movies_features.csv |
| 4 | 4_feature_selection | pick the best columns for vote_average |
| 5 | 5_probability | probabilities and distributions |
| 6 | 6_tests | hypothesis tests (t-tests between genres) |
| 7 | 7_pca | PCA and genre similarity, final insights |

Order: 1 first, then 2 and 3, then 4. Parts 5, 6 and 7 use movies_features.csv from part 3.

## Status
The notebooks only have the section headings and TODO notes for now. Each person works on their own notebook and pushes it. `data/processed/` and `docs/` are empty until their files are made.

## Run
```
pip install pandas numpy matplotlib seaborn scikit-learn scipy
```
Open the notebooks in order, 1 to 7.
