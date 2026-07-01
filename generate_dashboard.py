import os
import sys
from datetime import datetime
import requests

# Add current directory to path to import local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bot import get_weather, get_quote
from news_scraper import scrape_news_data

def generate_html(weather, quote, news_data, update_time):
    # Format news sections
    news_html = ""
    for site_name, articles in news_data.items():
        news_html += f'<div class="news-source"><h3>{site_name}</h3><ul>'
        if not articles:
            news_html += '<li><span class="error-msg">No headlines retrieved today.</span></li>'
        else:
            for a in articles:
                # Format pubdate a bit cleaner if possible (just taking first 16 chars)
                clean_date = a["pub_date"][:16] if len(a["pub_date"]) > 16 else a["pub_date"]
                news_html += f'''
                    <li>
                        <span class="news-date">{clean_date}</span>
                        <a class="news-link" href="{a["link"]}" target="_blank" rel="noopener noreferrer">{a["title"]}</a>
                    </li>
                '''
        news_html += '</ul></div>'

    # Extract weather parts if it starts with city name
    weather_display = weather
    if ":" in weather:
        weather_parts = weather.split(":", 1)
        weather_display = f'<span class="weather-city">{weather_parts[0]}</span><span class="weather-info">{weather_parts[1].strip()}</span>'
    else:
        weather_display = f'<span class="weather-info">{weather}</span>'

    # Handle quotes formatting
    quote_text = "No quote fetched."
    quote_author = "Unknown"
    if quote and quote.startswith('"'):
        try:
            parts = quote.rsplit(" - ", 1)
            quote_text = parts[0]
            quote_author = parts[1]
        except Exception:
            quote_text = quote

    # Premium glassmorphic template
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pulse Bot Dashboard</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;500;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-gradient: linear-gradient(135deg, #0b0f19 0%, #111827 50%, #030712 100%);
            --card-bg: rgba(17, 24, 39, 0.45);
            --card-border: rgba(255, 255, 255, 0.06);
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --accent: #8b5cf6;
            --accent-hover: #a78bfa;
            --accent-glow: rgba(139, 92, 246, 0.15);
            --success: #10b981;
            --font-display: 'Outfit', sans-serif;
            --font-sans: 'Plus Jakarta Sans', sans-serif;
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            background: var(--bg-gradient);
            color: var(--text-primary);
            font-family: var(--font-sans);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            line-height: 1.6;
            overflow-x: hidden;
        }}

        header {{
            max-width: 1200px;
            width: 90%;
            margin: 40px auto 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
        }}

        .brand {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}

        .logo-mark {{
            font-size: 2rem;
            font-weight: 800;
            font-family: var(--font-display);
            background: linear-gradient(135deg, #a78bfa 0%, #8b5cf6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -1px;
        }}

        .status-badge {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(16, 185, 129, 0.08);
            border: 1px solid rgba(16, 185, 129, 0.2);
            padding: 6px 14px;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            color: #34d399;
        }}

        .status-dot {{
            width: 8px;
            height: 8px;
            background-color: var(--success);
            border-radius: 50%;
            position: relative;
        }}

        .status-dot::after {{
            content: '';
            position: absolute;
            top: -2px;
            left: -2px;
            right: -2px;
            bottom: -2px;
            border-radius: 50%;
            border: 2px solid var(--success);
            animation: pulse 2s cubic-bezier(0.24, 0, 0.38, 1) infinite;
        }}

        @keyframes pulse {{
            0% {{ transform: scale(0.8); opacity: 0.8; }}
            100% {{ transform: scale(2.2); opacity: 0; }}
        }}

        .last-updated {{
            font-size: 0.85rem;
            color: var(--text-secondary);
            font-weight: 500;
        }}

        main {{
            max-width: 1200px;
            width: 90%;
            margin: 20px auto 60px auto;
            flex-grow: 1;
        }}

        .hero {{
            margin-bottom: 40px;
            padding: 40px;
            background: radial-gradient(circle at 10% 20%, rgba(139, 92, 246, 0.08) 0%, transparent 40%), var(--card-bg);
            border: 1px solid var(--card-border);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 24px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }}

        .hero h1 {{
            font-family: var(--font-display);
            font-size: 2.2rem;
            font-weight: 800;
            letter-spacing: -0.5px;
            margin-bottom: 8px;
            background: linear-gradient(to right, #ffffff, #e9d5ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}

        .hero p {{
            color: var(--text-secondary);
            font-size: 1.1rem;
            max-width: 600px;
        }}

        .grid {{
            display: grid;
            grid-template-columns: repeat(12, 1fr);
            gap: 24px;
        }}

        .card {{
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.2);
            transition: transform 0.3s cubic-bezier(0.2, 0.8, 0.2, 1), border-color 0.3s ease;
        }}

        .card:hover {{
            transform: translateY(-4px);
            border-color: rgba(139, 92, 246, 0.25);
            box-shadow: 0 10px 30px rgba(139, 92, 246, 0.05);
        }}

        .card-weather {{
            grid-column: span 5;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}

        .card-quote {{
            grid-column: span 7;
            display: flex;
            flex-direction: column;
            justify-content: center;
            background: radial-gradient(circle at 90% 10%, rgba(139, 92, 246, 0.05) 0%, transparent 50%), var(--card-bg);
        }}

        .card-news {{
            grid-column: span 12;
        }}

        .card-title {{
            font-family: var(--font-display);
            font-size: 1.3rem;
            font-weight: 600;
            color: var(--text-secondary);
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .weather-content {{
            margin-top: 10px;
        }}

        .weather-city {{
            display: block;
            font-size: 1.6rem;
            font-weight: 700;
            font-family: var(--font-display);
            margin-bottom: 8px;
            color: #fff;
        }}

        .weather-info {{
            display: block;
            font-size: 2.2rem;
            font-weight: 600;
            font-family: var(--font-display);
            color: #a78bfa;
            letter-spacing: -0.5px;
        }}

        .quote-body {{
            font-size: 1.5rem;
            font-weight: 400;
            font-style: italic;
            color: #f3f4f6;
            margin-bottom: 16px;
            position: relative;
            padding-left: 20px;
            border-left: 3px solid #8b5cf6;
        }}

        .quote-author {{
            font-size: 1rem;
            font-weight: 600;
            color: var(--text-secondary);
            text-align: right;
            padding-right: 10px;
        }}

        .news-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 10px;
        }}

        .news-source h3 {{
            font-family: var(--font-display);
            font-size: 1.1rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #c084fc;
            margin-bottom: 16px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            padding-bottom: 8px;
        }}

        .news-source ul {{
            list-style: none;
        }}

        .news-source li {{
            margin-bottom: 16px;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }}

        .news-date {{
            font-size: 0.75rem;
            font-weight: 500;
            color: var(--text-secondary);
        }}

        .news-link {{
            color: #e5e7eb;
            text-decoration: none;
            font-size: 0.95rem;
            font-weight: 400;
            transition: color 0.2s ease;
        }}

        .news-link:hover {{
            color: var(--accent-hover);
        }}

        .error-msg {{
            color: #ef4444;
            font-size: 0.9rem;
        }}

        footer {{
            border-top: 1px solid var(--card-border);
            padding: 40px 0;
            text-align: center;
            background: rgba(3, 7, 18, 0.4);
            margin-top: auto;
        }}

        .footer-content {{
            max-width: 1200px;
            width: 90%;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 20px;
            font-size: 0.9rem;
            color: var(--text-secondary);
        }}

        .footer-links {{
            display: flex;
            gap: 20px;
        }}

        .footer-link {{
            color: var(--text-secondary);
            text-decoration: none;
            font-weight: 500;
            transition: color 0.2s ease;
        }}

        .footer-link:hover {{
            color: #fff;
        }}

        /* Responsive Layouts */
        @media (max-width: 968px) {{
            .card-weather, .card-quote {{
                grid-column: span 12;
            }}
        }}

        @media (max-width: 640px) {{
            header {{
                flex-direction: column;
                align-items: flex-start;
                margin-top: 20px;
            }}
            .brand {{
                width: 100%;
                justify-content: space-between;
            }}
            .hero {{
                padding: 24px;
            }}
            .hero h1 {{
                font-size: 1.8rem;
            }}
            .footer-content {{
                flex-direction: column;
                text-align: center;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="brand">
            <span class="logo-mark">Pulse.</span>
            <div class="status-badge">
                <span class="status-dot"></span>
                <span>Active</span>
            </div>
        </div>
        <div class="last-updated">
            Last updated: {update_time}
        </div>
    </header>

    <main>
        <div class="hero">
            <h1>Daily Pulse Dashboard</h1>
            <p>An automated summary of weather forecasts, inspirational quotes, and global news feeds compiled daily by my backend taskbot.</p>
        </div>

        <div class="grid">
            <div class="card card-weather">
                <div class="card-title">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/><circle cx="12" cy="12" r="4"/></svg>
                    WEATHER
                </div>
                <div class="weather-content">
                    {weather_display}
                </div>
            </div>

            <div class="card card-quote">
                <div class="card-title">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
                    DAILY QUOTE
                </div>
                <div class="quote-body">
                    {quote_text}
                </div>
                <div class="quote-author">
                    — {quote_author}
                </div>
            </div>

            <div class="card card-news">
                <div class="card-title">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><path d="M16 8h2M16 12h2M16 16h2M6 8h6M6 12h6M6 16h6"/></svg>
                    LATEST HEADLINES
                </div>
                <div class="news-grid">
                    {news_html}
                </div>
            </div>
        </div>
    </main>

    <footer>
        <div class="footer-content">
            <div>
                &copy; {datetime.now().year} Pulse Bot. Automated via GitHub Actions.
            </div>
            <div class="footer-links">
                <a class="footer-link" href="https://github.com" target="_blank" rel="noopener noreferrer">GitHub Repository</a>
                <a class="footer-link" href="#" onclick="alert('This page updates automatically every morning at 7:00 AM IST via Python.')">How it works</a>
            </div>
        </div>
    </footer>
</body>
</html>
"""
    return html_content

def main():
    print("Initializing dashboard generation...")
    
    # 1. Fetch data
    print("Fetching weather info...")
    weather = get_weather("Thiruvananthapuram")
    
    print("Fetching quote...")
    quote = get_quote()
    
    print("Fetching news headlines...")
    news_data = scrape_news_data()
    
    # 2. Setup output folder
    output_dir = "public"
    os.makedirs(output_dir, exist_ok=True)
    
    # 3. Format update time
    update_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 4. Generate HTML
    print("Compiling template...")
    html_content = generate_html(weather, quote, news_data, update_time)
    
    # 5. Save HTML file
    output_path = os.path.join(output_dir, "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"Success: Dashboard generated successfully at: {output_path}")

if __name__ == "__main__":
    main()
