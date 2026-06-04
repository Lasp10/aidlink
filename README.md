# AidLink

Community resource navigator. Describes what you need, finds verified help near you — food banks, shelters, health clinics, financial assistance, and more.

Built for people in difficult situations who don't have time to navigate government websites or know which program they qualify for. Type your situation in plain language, get a ranked list of nearby resources with contact info, an eligibility analysis, and a step-by-step action plan.

Live at: [Lasp10/Aidlink](https://github.com/Lasp10/Aidlink)

---

## What it does

- **Natural language search** — "I need food for my family this week" returns ranked food banks near you, not a list of government program names
- **Eligibility analysis** — AI reads your situation and tells you which programs you likely qualify for
- **Action plan** — prioritized steps with phone numbers, addresses, and what documents to bring
- **Document checklist** — check off what you have as you gather it
- **Call scripts** — when you're nervous, having a script helps
- **Emergency hotlines** — always one tap away for crisis situations

---

## Stack

```
Flask + Python          # backend API
Google Places API       # nearby resource discovery
OpenStreetMap           # fallback geo data
OpenAI                  # eligibility analysis + action plan generation
SQLite                  # resource database
Vanilla HTML/CSS/JS     # frontend (no framework dependencies)
```

---

## Running locally

```bash
cd AIDLINK
cp aidlink.env.example aidlink.env   # add your API keys
pip install -r requirements.txt
python dynamic_app.py
```

Open `http://localhost:5000`

---

## API keys needed

- `OPENAI_API_KEY` — for eligibility analysis
- `GOOGLE_PLACES_API_KEY` — for resource discovery (optional, falls back to OSM)

See `aidlink.env.example` for the full list.

---

## Deployment

Render, Railway, or any platform with Python support. `render.yaml` and `railway.json` are included.

See `RENDER_DEPLOY.md` for step-by-step instructions.
