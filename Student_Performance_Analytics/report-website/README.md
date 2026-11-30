# Student Performance Analytics — Report Website

A responsive, static report website built from the project's README, mathematical formulation, testing report, generated report and Matplotlib charts.

## Preview locally

Open `index.html` in a web browser. No server, Python packages or internet connection are required.

## Publish with GitHub Pages

1. Upload the `report-website` folder to the root of your GitHub repository.
2. Open repository **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**.
4. Select branch `main` and folder `/ (root)` only if you move the website's `index.html` to the repository root. Otherwise, use a GitHub Actions Pages workflow or move the contents of `report-website` into a root-level `docs` folder and select `/docs`.
5. Save and wait for GitHub Pages to publish the site.

All assets are local relative paths. The site does not require an API key and does not send data to a server.

## Accuracy note

The KPI values and interpretations are based on `output/report.txt` and the project's documentation. The testing summary is based on `docs/testing_report.md`.


## Uploading a CSV
Open `index.html` and use the **Analyse your own CSV dataset** area. Choose or drag in a `.csv` file containing the exact numeric columns `GPA`, `StudyTimeWeekly`, and `Absences`. The browser calculates valid-row count, means, sample GPA variance, Pearson correlations, and draws charts. Other columns are ignored. Invalid rows with missing or non-numeric values in the three required columns are skipped. Files are processed locally in the browser and are not sent to a server. This interactive browser feature does not run the full Python regression or Gemini pipeline.
