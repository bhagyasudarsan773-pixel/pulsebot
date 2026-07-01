# 📰 Pulse Bot Dashboard

An automated daily information digest and alerting system. Pulse Bot runs scheduled backend scripts in Python using GitHub Actions, compiling real-time weather forecasts, daily inspirational quotes, and global news headlines. It delivers them straight to your email and publishes a live dashboard on GitHub Pages.

Live Demo Link: `https://<your-username>.github.io/<your-repo-name>/`

---

## 🚀 Features

- **Daily Pulse Dashboard**: A responsive, dark-mode, glassmorphic webpage hosted on GitHub Pages displaying weather, quotes, and news headlines.
- **Morning News Briefing**: Scrapes top news headlines from BBC News, TechCrunch, and NYT World RSS feeds and emails a formatted digest.
- **Real-Time Weather Alerts**: Monitors weather and emails instant alerts if rain is forecast or temperatures exceed 35°C.
- **Automated Pipeline**: Powered by GitHub Actions—no paid server hosting or 24/7 databases required.

---

## 🛠️ Architecture & Security

- **Serverless Backend**: The Python backend runs securely on GitHub Action runners for a few seconds every day.
- **Static Hosting**: The runner generates a static HTML page (`index.html`) and deploys it directly to GitHub Pages.
- **Secure Credentials**: All API keys and email SMTP passwords are encrypted as repository secrets, meaning visitors to the webpage can never access them.

---

## ⚙️ Setup Instructions for Your Portfolio

If you want to host this dashboard under your own GitHub account and feature it on your portfolio:

### 1. Enable GitHub Pages
1. Go to your repository on GitHub.
2. Click **Settings** -> **Pages**.
3. Under **Build and deployment** -> **Source**, choose **GitHub Actions** from the dropdown menu.

### 2. Configure Repository Secrets (Optional for Web Page, Required for Emails)
The website dashboard works *out of the box* without secrets using fallback services. However, if you want weather alerts and email updates:
1. Go to **Settings** -> **Secrets and variables** -> **Actions**.
2. Click **New repository secret** and add the following keys:
   - `OWM_API_KEY`: Your OpenWeatherMap API key (for weather alerting).
   - `EMAIL_SENDER`: The Gmail address used to send alerts.
   - `EMAIL_PASSWORD`: Your Gmail [App Password](https://support.google.com/accounts/answer/185833) (not your main password).
   - `EMAIL_RECEIVER`: The email address where you want to receive alerts and morning briefings.

### 3. Run the Bot
- The bot runs automatically every morning (cron schedules are defined in `.github/workflows/`).
- To run it immediately: Go to the **Actions** tab on GitHub, click **Deploy Portfolio Dashboard to Pages** in the left sidebar, click the **Run workflow** dropdown, and click the **Run workflow** button.

---

## 💻 Local Development

To run the project locally:

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd pulse_bot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the dashboard generator:
   ```bash
   python generate_dashboard.py
   ```
   This will create a `public/` directory containing the `index.html` file, which you can open directly in any browser.
