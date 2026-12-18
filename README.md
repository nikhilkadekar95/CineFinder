# CineFinder

CineFinder is a responsive browser-based movie discovery website.

## Run locally
Open `index.html` in a modern browser. For live data, add a TMDB API Read Access Token from **API settings**.

## Publish with GitHub Pages
The repository includes a GitHub Actions workflow at `.github/workflows/deploy-pages.yml`. In the repository, open **Settings → Pages** and set the source to **GitHub Actions**. Push to `main` (or manually run the workflow from Actions) to deploy.

Website URL: https://nikhilkadekar95.github.io/CineFinder/

## Data and privacy
Movie details, posters, ratings and India watch-provider listings are loaded from The Movie Database (TMDB). The token is stored in this browser's localStorage and sent directly to TMDB; it is not sent to a CineFinder server. Do not paste a private token into a public repository.

TMDB attribution: This product uses the TMDB API but is not endorsed or certified by TMDB.
