# Dr. Fahd Alfadda - Publications Dashboard

A fully auto-updating publications dashboard hosted on Netlify.

## Features
- ✅ Auto-updates from [Google Scholar](https://scholar.google.com/citations?hl=ar&user=enjHMgZq418C)
- ✅ Responsive design with chart and search
- ✅ DOI links and journal logos
- ✅ Deployed on Netlify

## How It Works
1. Netlify runs `scraper.py` on every deploy
2. Scraper fetches latest publications
3. `publications.json` is updated
4. `index.html` displays the data

➡️ **Live at**: https://your-site.netlify.app