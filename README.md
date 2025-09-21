# flask-porfolio

A tiny **hybrid monorepo**:
- `docs/` — static site (GitHub Pages)
- `server/` — minimal Flask app (for demos / richer showcases)

> GitHub Pages: **Settings → Pages → Source: `main` branch, Folder: `/docs`**.

---

## Table of Contents
- [Project Goals](#project-goals)
- [Repository Structure](#repository-structure)
- [Live Preview (GitHub Pages)](#live-preview-github-pages)
- [Run the Flask App Locally](#run-the-flask-app-locally)
- [Production Run (Gunicorn)](#production-run-gunicorn)
- [Docker (Optional)](#docker-optional)
- [Assets & Paths](#assets--paths)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Project Goals
- A **static portfolio** you can publish instantly with GitHub Pages.
- A **Flask showcase** you can run anywhere (localhost, Render, Railway, Fly.io, etc.).
- Keep both in one repository without stepping on each other.

---

## Repository Structure

```
flask-porfolio/
├─ README.md
├─ docs/                      # served by GitHub Pages
│  ├─ assets/
│  │  ├─ css/style.css
│  │  ├─ img/card.jpg
│  │  └─ js/main.js
│  └─ index.html
└─ server/                    # Flask app (local/prod hosting)
   ├─ Dockerfile
   ├─ app.py
   ├─ requirements.txt
   ├─ static/
   │  ├─ css/main.css
   │  ├─ img/card.jpg
   │  └─ js/main.js
   └─ templates/
      └─ index.html
```

- **Pages** uses `docs/index.html` with assets under `docs/assets/...`.
- **Flask** uses `templates/index.html` and `static/...` (standard Flask layout).

---

## Live Preview (GitHub Pages)

1. Commit & push the repo.
2. On GitHub: **Settings → Pages → Source**  
   - Branch: `main`  
   - Folder: `/docs`
3. Your site will be available at:
   ```
   https://<your-username>.github.io/<repo-name>/
   ```

---

## Run the Flask App Locally

```bash
cd server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run
python app.py
# Open http://127.0.0.1:5000
```

**Note:** The Flask template should reference assets like this:
```html
<link rel="stylesheet" href="{{ url_for('static', filename='css/main.css') }}">
<img src="{{ url_for('static', filename='img/card.jpg') }}" alt="Cover">
<script src="{{ url_for('static', filename='js/main.js') }}"></script>
```

---

## Production Run (Gunicorn)

```bash
cd server
pip install -r requirements.txt
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

- Behind a reverse proxy (Nginx/Caddy) or on platforms like Render/Railway/Fly.io/Heroku.

---

## Docker (Optional)

```bash
cd server

# Build
docker build -t flask-porfolio .

# Run
docker run --rm -p 5000:5000 flask-porfolio

# Open http://127.0.0.1:5000
```

---

## Assets & Paths

- **GitHub Pages (docs/):**  
  Use relative paths like `assets/css/style.css`, `assets/img/card.jpg`.

- **Flask (server/):**  
  Use Flask’s `url_for('static', filename='...')`:
  - CSS → `css/main.css`
  - JS → `js/main.js`
  - Image → `img/card.jpg`

Keeping **two separate asset trees** avoids conflicts and keeps each environment simple.

---

## Troubleshooting

**CSS not applying on Flask**
- Ensure file exists: `server/static/css/main.css`
- Template link should be:
  ```html
  <link rel="stylesheet" href="{{ url_for('static', filename='css/main.css') }}">
  ```
- Dev cache: restart Flask and **hard refresh** (Ctrl/Cmd + Shift + R).

**Image not showing on Flask**
- Verify the file path: `server/static/img/card.jpg`
- Open it directly: http://127.0.0.1:5000/static/img/card.jpg
- In template:
  ```html
  <img src="{{ url_for('static', filename='img/card.jpg') }}" alt="Cover">
  ```

**Image not showing on Pages**
- Verify path and case-sensitivity: `docs/assets/img/card.jpg`
- In `docs/index.html`:
  ```html
  <img src="assets/img/card.jpg" alt="Cover">
  ```

**Looks different between Pages and Flask**
- That’s expected if CSS/paths differ.  
  Pages uses `docs/assets/...`, Flask uses `static/...`. Keep each side using its native paths.

---

## License
Add your preferred license (MIT/Apache-2.0/etc.) and place it at the repo root as `LICENSE`.
