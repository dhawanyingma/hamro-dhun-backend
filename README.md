# Hamro Dhun Backend

A Flask and PostgreSQL REST API for storing and retrieving songs, lyrics, and chords. This repository is the backend for the Hamro Chords project and is currently focused on the backend foundation and Songs API.

## Current status

The API currently includes:

- A basic health endpoint and database connectivity check
- Song creation, listing, retrieval, update, and deletion
- Search across song titles, artists, and lyrics
- PostgreSQL persistence and database migrations
- Swagger API documentation

This is an in-progress learning project. The frontend, authentication, favorites, and other roadmap features are not implemented here yet.

## Technology

- Python
- Flask
- PostgreSQL
- SQLAlchemy and Flask-SQLAlchemy
- Flask-Migrate (Alembic)
- Flasgger / Swagger UI
- Flask-CORS

## Getting started

### Prerequisites

- Python 3
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone <repository-url>
cd mero-dhun-backend
```

### 2. Create and activate a virtual environment

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create a PostgreSQL database

Create a local PostgreSQL database for the project. For example, you can name it `hamro_dhun`.

### 5. Configure environment variables

Create a `.env` file in the project root:

```dotenv
DATABASE_URL=postgresql://USER:PASSWORD@localhost:5432/hamro_dhun
FRONTEND_ORIGIN=http://localhost:3000
```

Replace `USER` and `PASSWORD` with your local PostgreSQL credentials. Set `FRONTEND_ORIGIN` to the origin where your frontend runs. The application requires both variables to start.

Do not commit `.env` or real credentials to source control.

### 6. Apply database migrations

This repository already contains a migrations directory, so do not run `db init` for a normal setup.

```bash
python -m flask --app run db upgrade
```

When you change a model and need a new migration:

```bash
python -m flask --app run db migrate -m "describe the schema change"
python -m flask --app run db upgrade
```

Review generated migration files before applying them, especially before using migrations against important data.

### 7. Run the API

```bash
python run.py
```

The development server runs at:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/apidocs/`

The current `run.py` enables Flask debug mode. Use a production WSGI server and production configuration before deploying.

## API reference

All routes below are relative to `http://127.0.0.1:8000`.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Check that the API is responding |
| `GET` | `/test_db` | Check database connectivity |
| `GET` | `/songs` | List songs |
| `GET` | `/songs/<id>` | Retrieve a song by ID |
| `POST` | `/songs` | Create a song |
| `PATCH` | `/songs/<id>` | Update one or more song fields |
| `DELETE` | `/songs/<id>` | Delete a song |
| `GET` | `/songs/search?q=<term>` | Search titles, artists, and lyrics |

### Song fields

- `title` — required string
- `artist` — required string
- `lyrics` — required string
- `chords` — optional string

### Create a song

```bash
curl -X POST http://127.0.0.1:8000/songs \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Example Song",
    "artist": "Example Artist",
    "lyrics": "Example lyrics",
    "chords": "C G Am F"
  }'
```

A successful request returns `201 Created`.

### List songs

```bash
curl http://127.0.0.1:8000/songs
```

### Get a song by ID

```bash
curl http://127.0.0.1:8000/songs/1
```

### Search songs

Search is case-insensitive and matches title, artist, or lyrics:

```bash
curl "http://127.0.0.1:8000/songs/search?q=example"
```

A missing or blank `q` parameter returns `400 Bad Request`.

### Update a song

Updates currently use `PATCH`, not the `PUT` method listed in the project roadmap. Include only the fields to change:

```bash
curl -X PATCH http://127.0.0.1:8000/songs/1 \
  -H "Content-Type: application/json" \
  -d '{"chords": "D A Bm G"}'
```

### Delete a song

```bash
curl -X DELETE http://127.0.0.1:8000/songs/1
```

## Project structure

```text
.
├── app/
│   ├── __init__.py          # Flask app configuration and extensions
│   ├── extensions.py        # SQLAlchemy and migration extensions
│   ├── routes.py            # API routes
│   └── models/
│       └── songs.py         # Song database model
├── migrations/              # Alembic migration history
├── requirements.txt         # Python dependencies
└── run.py                   # Development server entry point
```

## Current limitations and roadmap notes

- The roadmap specifies `PUT /songs/<id>`; the backend currently implements `PATCH /songs/<id>`.
- The search endpoint reads a `sort` query parameter, but it is not currently used. Search results are ordered by title.
- CORS is currently configured for `GET` requests. Cross-origin browser requests that create, update, or delete songs may need additional CORS configuration.
- Authentication, user accounts, favorites, a React frontend, and deployment configuration are planned roadmap work, not current backend features.

The project's longer-term roadmap includes search improvements, a frontend, authentication and favorites, community contributions, chord tools, deployment, AI features, and production engineering. The current priority remains completing and stabilizing the backend foundation and Songs API.