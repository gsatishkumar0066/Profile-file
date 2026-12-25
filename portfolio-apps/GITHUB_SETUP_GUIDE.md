# GitHub Resume Portfolio Setup Guide

This kit gives you a clean, resume-ready GitHub setup with a profile README and three practical, documented repositories you can customize and push in minutes.

## What's Inside

1. `profile-readme/` — Your special `<your-username>/<your-username>` profile README.
2. `taskflow-api/` — REST API for project & task management (Python, SQLite, FastAPI-ready structure, Docker, GitHub Actions CI, unit tests).
3. `expense-lens-cli/` — Zero-dependency Python CLI tool for personal expense tracking, budgets, and CSV reports (SQLite + `unittest` suite).
4. `devmetrics-dashboard/` — Responsive, dark-mode-ready project & sprint dashboard (HTML/CSS/JS, ready for GitHub Pages).

## Step 1: Customize Placeholders

Search the folder for `[` and replace every placeholder with your real details:
- `[Your Name]`
- `[your-username]`
- `[your-email@example.com]`
- `[linkedin-url]`
- `[your-city-or-country]`
- `[Target Role]` (for example, `Software Engineer` or `Full-Stack Developer`)

## Step 2: Create the Repositories on GitHub

Go to `https://github.com/new` and create these 4 public repositories (leave "Add a README file" unchecked since this kit already includes them):

1. `<your-username>` (exact match to your GitHub username so GitHub displays it on your profile)
2. `taskflow-api` — Description: `RESTful task and project management API with SQLite persistence, filtering, and automated tests.`
3. `expense-lens-cli` — Description: `Zero-dependency Python CLI for tracking expenses, category budgets, and CSV reports.`
4. `devmetrics-dashboard` — Description: `Interactive sprint and project metrics dashboard built with vanilla HTML, CSS, and JavaScript.`

## Step 3: Push Each Folder as Its Own Repo

Run these commands inside each folder (replace `<your-username>` with your GitHub username):

```bash
cd profile-readme
git init -b main
git add .
git commit -m "Add GitHub profile README"
git remote add origin https://github.com/<your-username>/<your-username>.git
git push -u origin main
```

Repeat the same flow for `taskflow-api`, `expense-lens-cli`, and `devmetrics-dashboard`.

## Step 4: Polish Your Profile

1. **Pin your 3 project repos**: On your GitHub profile page, click **Customize your pins** and select `taskflow-api`, `expense-lens-cli`, and `devmetrics-dashboard`.
2. **Add topics**: In each repo, click the gear icon next to **About** and add relevant topics (e.g., `python`, `rest-api`, `sqlite`, `cli`, `javascript`, `dashboard`, `docker`).
3. **Enable GitHub Pages** for `devmetrics-dashboard`:
   - Open `devmetrics-dashboard` → **Settings** → **Pages**.
   - Under **Build and deployment**, select **Deploy from a branch**, pick `main` and `/ (root)`, then click **Save**.
   - Add the live Pages URL to the repo's **About** section and your profile README.
4. **Update your own work**: Add a license if desired, make real commits as you extend each project, and practice walking through the architecture before interviews.
