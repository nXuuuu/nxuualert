# nXuu Alert Server (Vercel)

Webhook bridge that forwards TradingView alerts to Telegram.
No sleep/spin-down — Vercel free tier is always on.

---

## File Structure
```
nxuu-alert-vercel/
├── api/
│   └── index.py       ← the webhook handler
├── vercel.json        ← routing config
├── requirements.txt   ← python deps
└── .env.example       ← env variable template
```

---

## Step 1 — Get your Telegram Channel Chat ID
Open this in your browser (replace YOUR_BOT_TOKEN):
```
https://api.telegram.org/botYOUR_BOT_TOKEN/getUpdates
```
Look for: "chat":{"id": -100XXXXXXXXX}
That number is your CHAT_ID.

---

## Step 2 — Deploy to Vercel
1. Upload this folder to a GitHub repo (can be private)
2. Go to https://vercel.com → New Project → import your repo
3. Add Environment Variables:
   - BOT_TOKEN  → your Telegram bot token
   - CHAT_ID    → your channel chat ID (e.g. -1001234567890)
   - SECRET_KEY → any password you choose (e.g. xauusd2025)
4. Click Deploy
5. Your webhook URL will be:
   https://your-project-name.vercel.app/api/index?key=YOUR_SECRET_KEY

---

## Step 3 — TradingView Alert Setup
When creating an alert on your indicator:
1. Go to Notifications tab
2. Enable Webhook URL
3. Paste your webhook URL from Step 2
4. In the Message box, paste one of these (edit range manually per zone):

BULLISH zone:
{"text": "🟢 BULLISH ZONE HIT\n━━━━━━━━━━━━━━━━━━\n🪙 {{ticker}} | Zone 1 · OB\n📊 Range: 2680.00–2695.00\n💰 Price: {{close}}\n━━━━━━━━━━━━━━━━━━\n📈 Price has risen UP into the zone\n⚡ Watching for bounce UP from zone"}

BEARISH zone:
{"text": "🔴 BEARISH ZONE HIT\n━━━━━━━━━━━━━━━━━━\n🪙 {{ticker}} | Zone 1 · OB\n📊 Range: 2680.00–2695.00\n💰 Price: {{close}}\n━━━━━━━━━━━━━━━━━━\n📉 Price has fallen DOWN into the zone\n⚡ Watching for rejection DOWN from zone"}

---

## No UptimeRobot needed!
Vercel serverless functions are always available — no spin-down on free tier.
