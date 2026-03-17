# Hall Check-in Bot

Posts a weekly GroupMe message to The Hangar every Monday at noon EST. Rotates focus each week: food → sports → social → arts.

## Setup (10 min)

### 1. Get an Anthropic API key
- Go to console.anthropic.com
- Create an API key
- Add a few dollars of credit (~$0.01 per run, you'll spend less than $0.10 total)

### 2. Push to GitHub
Create a new repo and push this folder:
```bash
git init
git add .
git commit -m "init"
git remote add origin https://github.com/YOUR_USERNAME/hall-checkin.git
git push -u origin main
```

### 3. Add secrets to your GitHub repo
- Go to your repo on GitHub
- Settings → Secrets and variables → Actions → New repository secret
- Add these two:

| Secret name | Value |
|---|---|
| `ANTHROPIC_API_KEY` | your key from console.anthropic.com |
| `GROUPME_BOT_ID` | `1ffd20b8663c965b3a2047f5bf` |

### 4. That's it
GitHub Actions runs the bot every Monday at 12pm EST for free. No accounts, no servers, no credit card.

## Manually trigger a run
- Go to your repo on GitHub
- Click the "Actions" tab
- Click "Weekly Hall Check-in" → "Run workflow"

## Focus rotation
Automatically rotates each week:
1. Free food
2. Sports & watch parties
3. Club & social events
4. Arts & culture

## Stopping it
When you graduate in May — go to Actions tab → Weekly Hall Check-in → click the three dots → Disable workflow. Or just delete the repo.
