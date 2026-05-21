# Hoppy Chatbot 🛴

Customer support chatbot for [Hoppy](https://www.behoppy.be), an e-bike sharing service in Gent, Belgium.

## Stack

| Layer | Tech |
|-------|------|
| Backend | Python Flask + Anthropic Claude API |
| Frontend | Single HTML file (no build step) |
| Deploy | Render.com (backend) + Vercel (frontend) |

---

## Local Setup

### 1. Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create `backend/.env`:

```bash
cp backend/.env.example backend/.env
# Edit .env and add your key:
# ANTHROPIC_API_KEY=sk-ant-...
```

Run the Flask server:

```bash
cd backend
python app.py
# → Running on http://localhost:5000
```

### 2. Frontend

Open `frontend/chat-widget.html` directly in your browser — no server needed for local dev.

The frontend auto-detects `localhost` and points to `http://localhost:5000/api/chat`.

---

## API

### `POST /api/chat`

**Request:**
```json
{
  "message": "How do I unlock a bike?",
  "conversation_history": [
    { "role": "user", "content": "Hi!" },
    { "role": "assistant", "content": "Hey! How can I help? 🛴" }
  ]
}
```

**Response:**
```json
{
  "reply": "Easy! 🛴\n1. Open Hoppy app\n2. Scan QR code...",
  "confidence": 0.95
}
```

### `GET /api/health`

Returns `{"status": "ok"}` — used by Render health checks.

---

## Deploy

### Backend → Render.com

1. Push repo to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your repo — Render detects `render.yaml` automatically
4. Add environment variable: `ANTHROPIC_API_KEY` = your key
5. Deploy — note the URL (e.g. `https://hoppy-chatbot-backend.onrender.com`)

### Frontend → Vercel

1. Update `API_URL` in `frontend/chat-widget.html` (line with `onrender.com`) to match your Render URL
2. Go to [vercel.com](https://vercel.com) → New Project → Import repo
3. Vercel detects `vercel.json` automatically
4. Deploy

---

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `ANTHROPIC_API_KEY` | Anthropic API key from [console.anthropic.com](https://console.anthropic.com) | Yes |

---

## Project Structure

```
hoppy-chatbot/
├── backend/
│   ├── app.py              # Flask API
│   ├── knowledge_base.py   # FAQ + system prompt
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── chat-widget.html    # Full chat UI (inline CSS + JS)
│   └── index.html          # Redirect to widget
├── render.yaml             # Render deployment config
├── vercel.json             # Vercel deployment config
├── .gitignore
└── README.md
```

---

## Customization

- **Knowledge base**: Edit `backend/knowledge_base.py` → `HOPPY_FAQ`
- **Bot personality**: Edit `SYSTEM_PROMPT` in the same file
- **Colors**: CSS variables in `chat-widget.html` (`--hoppy-green`, etc.)
- **Quick replies**: Edit the buttons in `chat-widget.html`
