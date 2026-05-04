# SlideSpeak Presentation Generator

An AI-powered presentation generation tool built on the **SlideSpeak API**. Includes a clean web UI and Python scripts to generate, edit, upload, and download PowerPoint presentations — all programmatically.

---

## Features

- **AI Presentation Generation** — Generate full slide decks from a text prompt with tone, verbosity, language, and slide count control
- **Document Upload** — Upload existing PDF/DOCX/PPTX files as source material for generation
- **Presentation Editing** — Edit existing PPTX files by replacing named shapes with new content
- **Data Source Selection** — Optionally pull content from Wikipedia, Google Scholar, or Britannica
- **Task Polling** — Async generation with automatic status polling until completion
- **Instant Download** — Get a direct download link once the presentation is ready
- **Web UI** — Clean single-page HTML interface — no framework needed, open directly in browser

---

## Tech Stack

| Layer | Technology |
|---|---|
| AI Generation | SlideSpeak API |
| Frontend | Vanilla HTML + CSS + JavaScript |
| Python Scripts | Requests library |
| Output Format | PowerPoint (.pptx) |

---

## Project Structure

```
slidespeak-presentation-generator/
│
├── index.html          # Full web UI — upload, generate, edit presentations
├── main.py             # Python script — SlideSpeak API exploration & testing
├── requirements.txt    # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

---

## Getting Started

### Option A — Web UI (Recommended)

1. Get your API key from [slidespeak.co](https://slidespeak.co)
2. Open `index.html` in your browser
3. Replace `YOUR_API_KEY_HERE` in `index.html` with your actual key:
   ```js
   const API_KEY = 'your-actual-api-key';
   ```
4. Use the 3-step UI to upload, generate, and edit presentations

### Option B — Python Scripts

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your API key in `main.py`:
   ```python
   headers = { "Content-Type": "application/json", "X-API-Key": "your-actual-api-key" }
   ```
3. Uncomment the section you want to run and execute:
   ```bash
   python main.py
   ```

---

## Web UI Walkthrough

### Step 1 — Upload Document (Optional)
Upload a PDF, DOCX, or PPTX as source material. The generator will use its content to build slides.

### Step 2 — Generate Presentation
| Field | Description |
|---|---|
| Topic / Prompt | What the presentation should be about |
| Language | Output language (English, Arabic, Spanish, French, German, Chinese) |
| Number of Slides | Leave blank to let AI decide |
| Tone | Default, Casual, Professional, Funny, Educational, Sales Pitch |
| Verbosity | Concise / Standard / Text-Heavy |
| Additional Instructions | Extra context for the AI |
| Data Sources | Optionally pull from Wikipedia, Google Scholar, Britannica |

### Step 3 — Edit Existing Presentation
Upload any `.pptx` file and replace named shapes with new text content. Shape names must match exactly as defined in PowerPoint.

---

## Python Script Reference

Uncomment the relevant section in `main.py` to use each feature:

| Section | Description |
|---|---|
| Get All Templates | List available SlideSpeak templates |
| Get Branded Templates | List branded templates |
| Generate Presentation | Create a new presentation from text |
| Task Status | Poll an async generation task |
| Download Presentation | Get a download URL for a completed presentation |
| Upload Document | Upload PDF or PPTX as source material |

---

## API Flow

```
User Input (topic, tone, etc.)
        │
        ▼
POST /presentation/generate  ──▶  Returns task_id
        │
        ▼
GET /task_status/{task_id}   ──▶  Poll until SUCCESS
        │
        ▼
GET /presentation/download/{id}  ──▶  Download URL
```

---

## Security Note

> ⚠️ **Never commit your real API key to GitHub.**
> The `index.html` and `main.py` files use the placeholder `YOUR_API_KEY_HERE`.
> Replace it locally and keep your key out of version control.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built by [Syed Wasif Ali](https://github.com/SyedWasifAli2136) · AI Engineer*
