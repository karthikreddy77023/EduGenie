# EduGenie

EduGenie is an AI-powered learning assistant for answers, concept explanations, quiz generation, note summaries, study roadmaps, recommendations, and local learning history.

## Requirements

Install these before starting:

| Requirement | Version | Purpose |
| --- | --- | --- |
| Python | 3.12 or newer | Runs the FastAPI application. |
| pip | Included with Python | Installs libraries. |
| Google Gemini API key | Active key | Enables AI responses. |
| Git (optional) | Latest | Clones a repository. |
| Docker Desktop (optional) | Latest | Runs the app in a container. |

Check Python is available:

~~~powershell
python --version
pip --version
~~~

If Python is not recognised, install it from [python.org](https://www.python.org/downloads/), select **Add Python to PATH** during installation, then reopen VS Code or PowerShell.

## Required libraries

Install all project libraries with the requirements file. They are pinned in [requirements.txt](requirements.txt).

| Library | Purpose |
| --- | --- |
| fastapi | Web framework, routing, validation, and API documentation. |
| uvicorn[standard] | ASGI server used to run the project. |
| sqlalchemy | SQLite ORM and database access. |
| pydantic-settings | Environment-variable configuration. |
| python-dotenv | Reads the local .env file. |
| jinja2 | HTML template rendering. |
| google-genai | Official Google Gemini SDK. |
| tenacity | Retry handling for temporary AI API errors. |
| pytest | Automated tests. |
| httpx | HTTP testing client. |

## Run locally: Windows and PowerShell

### 1. Open the project folder

Open the project folder in VS Code, then open its terminal with Ctrl + backtick.

Or run:

~~~powershell
cd "C:\Users\palur\OneDrive\รูปภาพ\Desktop\ai_ project"
~~~

### 2. Create a virtual environment

This isolates the project's Python libraries.

~~~powershell
python -m venv .venv
~~~

### 3. Activate the virtual environment

~~~powershell
.\.venv\Scripts\Activate.ps1
~~~

The terminal should begin with (.venv).

If PowerShell says script execution is disabled, run this once for the current terminal, then activate again:

~~~powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
~~~

### 4. Install all libraries

~~~powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
~~~

Wait until installation finishes without errors.

### 5. Add your Gemini API key

Create a Google API key at [Google AI Studio](https://aistudio.google.com/app/apikey).

Create .env from the safe template:

~~~powershell
Copy-Item .env.example .env
~~~

Open .env and add your real key after the equals sign:

~~~env
GEMINI_API_KEY=your_google_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=sqlite:///./edugenie.db
APP_ENV=development
LOG_LEVEL=INFO
~~~

Do not use quotation marks around the key. Never share or commit .env; it is already listed in .gitignore. Restart the server whenever .env changes.

The website loads without a key, but its AI tools will not generate content until a valid key is configured.

### 6. Start the server

Keep (.venv) active and run:

~~~powershell
uvicorn app.main:app --reload
~~~

You should see:

~~~text
Uvicorn running on http://127.0.0.1:8000
~~~

### 7. See the output

Open one of these addresses in your browser:

| Page | Address |
| --- | --- |
| Landing page | http://127.0.0.1:8000 |
| Learning dashboard | http://127.0.0.1:8000/dashboard |
| Interactive API documentation | http://127.0.0.1:8000/docs |
| OpenAPI JSON schema | http://127.0.0.1:8000/openapi.json |

Use the dashboard to ask a question or select another learning tool. Completed AI requests are saved in History.

### 8. Stop the server

Press Ctrl + C in the terminal. To leave the virtual environment:

~~~powershell
deactivate
~~~

## Run tests

Activate .venv, then run:

~~~powershell
pytest -q
~~~

The suite verifies the landing page, settings API, and request validation.

## Docker (optional)

Install and start Docker Desktop. Create and configure .env first, then run:

~~~powershell
docker compose up --build
~~~

Open http://127.0.0.1:8000. Stop it with:

~~~powershell
docker compose down
~~~

## Features

- Detailed AI answers, plain-language explanations, facts, and examples
- Beginner, intermediate, and advanced concept explanations
- MCQ, true/false, and short-answer quiz generation
- Notes summaries with keywords, key concepts, and exam tips
- Personalised learning roadmaps and study recommendations
- Searchable local activity history and Gemini configuration status
- Responsive dark glassmorphism interface

## Project layout

~~~text
app/                    FastAPI application
  routers/              Page and REST endpoints
  services/             Gemini, prompts, and history logic
  utils/                Reusable helper functions
static/                 CSS, JavaScript, and image assets
templates/              Jinja HTML pages
tests/                  Automated tests
docs/                   Operational documentation
scripts/                Local utility scripts
.env.example            Safe configuration template
requirements.txt        Required Python packages
~~~

## Troubleshooting

| Problem | Solution |
| --- | --- |
| Python is not recognised | Install Python, add it to PATH, then reopen the terminal. |
| Activation is blocked | Run the process-scoped Set-ExecutionPolicy command above. |
| ModuleNotFoundError | Activate (.venv) and run pip install -r requirements.txt. |
| Gemini is not configured | Add GEMINI_API_KEY to .env, save it, and restart Uvicorn. |
| AI request fails | Check your Gemini key, API access, internet connection, and server logs. |
| Port 8000 is in use | Run uvicorn app.main:app --reload --port 8001, then open port 8001. |
| Reset local data | Stop the server and delete edugenie.db; this permanently removes history. |

## Production notes

For production, set APP_ENV=production, store the Gemini key in your hosting provider's secret manager, deploy behind HTTPS, and migrate from SQLite to a managed relational database before running multiple app instances.

