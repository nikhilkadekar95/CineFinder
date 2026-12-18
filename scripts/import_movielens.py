import csv, io, json, re, zipfile, collections
import pandas as pd

archive = "ml-32m.zip"
with zipfile.ZipFile(archive) as z:
    sums = collections.defaultdict(float)
    counts = collections.defaultdict(int)
    with z.open("ml-32m/ratings.csv") as stream:
        for chunk in pd.read_csv(stream, chunksize=1_000_000):
            grouped = chunk.groupby("movieId")["rating"].agg(["sum", "count"])
            for movie_id, row in grouped.iterrows():
                sums[int(movie_id)] += float(row["sum"])
                counts[int(movie_id)] += int(row["count"])

    links = {}
    with z.open("ml-32m/links.csv") as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8")):
            links[int(row["movieId"])] = (row["imdbId"], row["tmdbId"])

    catalogue = []
    with z.open("ml-32m/movies.csv") as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8")):
            mid = int(row["movieId"])
            title = row["title"]
            match = re.search(r"\\((\\d{4})\\)\\s*$", title)
            year = int(match.group(1)) if match else None
            clean_title = re.sub(r"\\s*\\(\\d{4}\\)\\s*$", "", title).strip()
            genres = [g for g in row["genres"].split("|") if g and g != "(no genres listed)"]
            if not genres:
                genres = ["Uncategorized"]
            n = counts.get(mid, 0)
            average = sums[mid] / n * 2 if n else None
            imdb, tmdb = links.get(mid, ("", ""))
            catalogue.append({
                "id": 100000 + mid,
                "title": clean_title or title,
                "year": year,
                "rating": round(average, 1) if average is not None else None,
                "genre": genres[0],
                "genres": genres,
                "overview": "Plot summary is not included in the MovieLens dataset.",
                "platforms": [],
                "status": "Released",
                "ratingCount": n,
                "imdbUrl": "https://www.imdb.com/title/tt" + imdb.zfill(7) + "/" if imdb else None,
                "tmdbUrl": "https://www.themoviedb.org/movie/" + tmdb if tmdb else None
            })

catalogue.sort(key=lambda m: (m["ratingCount"], m["rating"] or 0), reverse=True)
with open("movielens-10000.json", "w", encoding="utf-8") as output:
    json.dump(catalogue[:10000], output, ensure_ascii=False, separators=(",", ":"))
print("Created 10,000 MovieLens movie records.")
