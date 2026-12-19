# 🧠 MindMap AI – Intelligent Thought and Idea Organizer

Open the site and a tiny robot, **Mindy**, greets you: "Hi! What's for today?".
Tap her to open the dashboard, upload a **PDF** (or paste notes) and get an interactive mind map.
Mindy stays in the bottom-left corner and changes expression (happy, excited, thinking, sad).

## Run
```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
CLI: `python main.py yourfile.pdf` (writes `.html`, `.md`, `.json` to `outputs/`).

## AI quality (optional)
Works with no setup (local engine). To use Claude automatically, set `ANTHROPIC_API_KEY` before starting:
`set ANTHROPIC_API_KEY=your_key` (Windows) or `export ANTHROPIC_API_KEY=your_key` (Mac/Linux).

## Structure
```
app.py                 landing + dashboard (Streamlit)
main.py                CLI
mindmap_ai/robot.py    Mindy SVG moods + pastel CSS
mindmap_ai/extract.py  PDF/TXT/MD reading
mindmap_ai/offline.py  local engine
mindmap_ai/llm.py      Claude engine
mindmap_ai/export.py   interactive HTML / Markdown / JSON
```
Scanned PDFs (images) need OCR first.
