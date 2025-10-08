* * * * *

`# 🧠 FaceAPI --- Face Recognition Backend (MVP in Progress)

**Status:** 🧩 Active Development (Phase 1: Core API)
**Owner:** Oreste Twizeyimana
**Stack:** Python 3.12 - FastAPI - Pydantic v2 - JWT - Docker - CI/CD (Planned)

---

## 📘 Overview

**FaceAPI** is a modular and extensible backend designed to handle **face recognition, verification, and authentication workflows**.
It serves as the foundation for a scalable system that will later integrate a **CLI tool (`facectl`)**, background processing, and full user authentication logic.

The project is being developed iteratively to ensure **high hygiene standards**, **clean architecture**, and **scalability** --- transforming from a prototype API into a production-ready platform.

---

## 🎯 Vision

The long-term goal is to deliver a robust facial identity microservice that can:
- 🧩 **Register** faces and associate metadata.
- 🎯 **Verify** uploaded faces against existing records.
- 🔐 **Authenticate** requests with JWT-based tokens.
- ⚙️ **Expose endpoints** for a command-line client (`facectl`) and web dashboard.
- 🚀 **Scale** easily to multi-instance deployments (Docker + Postgres + Celery workers).

This will be achieved progressively through **three major phases (~55 total working hours)**.

---

## ⚙️ Architecture Snapshot`

faceapi/\
├─ src/\
│ └─ faceapi/\
│ ├─ main.py # App factory + route inclusion\
│ ├─ settings.py # Pydantic settings for environment config\
│ ├─ api/\
│ │ ├─ routes/\
│ │ │ ├─ auth/ # login, refresh, me\
│ │ │ └─ faces/ # register, verify\
│ │ └─ deps.py # shared dependencies (auth, db)\
│ ├─ services/ # auth, embeddings, verification logic\
│ ├─ domain/ # Pydantic models (request/response DTOs)\
│ ├─ in_memory_db.py # temporary data store for MVP\
│ └─ utils/ # helper utilities (hashing, time, etc.)\
├─ tests/ # unit and integration tests (upcoming)\
├─ README.md # development log and documentation\
├─ .gitignore # ignore rules (to be added)\
└─ pyproject.toml # project metadata and dependencies (planned)

 `---
## ✅ Current Progress --- *Phase 1: API MVP*

**Objective:** Establish a working FastAPI backend with functional endpoints for login, face registration, and verification (stubbed logic).

| Area | Status | Description |
|------|--------|-------------|
| 🧩 Project Scaffolding | ✅ Done | Folder structure and app factory established. |
| 🧠 Settings System | ✅ Done | Configured `pydantic-settings` for environment variables. |
| ⚙️ Health Endpoint | ✅ Done | `/healthz` implemented and returns `{status: ok}`. |
| 🔐 Auth System | ✅ Done | `/auth/login`, `/auth/refresh`, and `require_a_bearer_token` dependency working. |
| 🪪 Face Registration | ✅ Done | `/faces/register` stores name and image data (base64). |
| 🧾 Face Verification | ✅ Done | `/faces/verify` returns simulated match result from in-memory store. |
| 🧰 In-Memory Database | ✅ Done | Temporary store (`STORE`) working with CRUD-like access. |
| 🧪 Unit Tests | ⏳ Pending | Initial pytest coverage to validate endpoints. |
| 🧱 Packaging / CI | ⏳ Pending | Add `pyproject.toml`, ruff linting, and GitHub Actions CI. |
| 🐳 Docker Support | ⏳ Pending | Container setup for reproducible local runs. |

---
## 🧭 Roadmap --- Upcoming Phases

### **🩵 Phase 1.5 --- Hygiene & Continuous Integration**
Focus: project readiness, developer tooling, and security hygiene.

**Planned Tasks**
- [ ] Create `pyproject.toml` with full dependency lists and dev extras (`pytest`, `ruff`, `pip-audit`).
- [ ] Add `.gitignore` and configure virtual environment exclusions.
- [ ] Implement GitHub Actions CI:
  - Install dependencies.
  - Run `ruff check`, `pytest`, and `pip-audit`.
  - Generate coverage report.
- [ ] Add Dependabot configuration for weekly dependency updates.
- [ ] Add a simple Dockerfile and docker-compose.yml for the API.

**Deliverable:**
Green CI pipeline with tests, coverage, and build artifacts for FastAPI app.

---
### **💻 Phase 2 --- CLI Integration (facectl)**
Focus: client-side control and user interaction.

**Goals**
- Build `facectl` CLI with subcommands:
  - `auth login`
  - `faces register`
  - `faces verify`
- Integrate API calls using `requests` library.
- Handle authentication locally (store JWT in a config file).
- Add CLI-level tests and packaging.
- Introduce configuration management (`~/.facectl/config.json`).

**Deliverable:**
Command-line tool that interacts seamlessly with the API (end-to-end login → register → verify flow).

---
### **🚀 Phase 3 --- Scalable Production Upgrade**
Focus: robustness, async scaling, and deployment.

**Goals**
- Migrate storage from in-memory dict → PostgreSQL + `pgvector` for embeddings.
- Introduce `Celery` or `RQ` worker for asynchronous embedding processing.
- Integrate **DeepFace** or **face_recognition (dlib)** for real facial embeddings.
- Implement JWT refresh/revoke logic and role-based authorization.
- Add rate limiting, CORS middleware, and OpenTelemetry observability.
- Create Docker Compose setup and deploy to **Render / Azure App Service**.

**Deliverable:**
Production-ready, cloud-deployable system with metrics, monitoring, and fault tolerance.

---
## 🧪 Example API Usage (MVP)

### **Login**
```bash
POST /api/auth/login
{
  "username": "demo",
  "password": "demo"
}

Response:
{
  "access_token": "Dummy text",
  "token_type": "Bearer",
  "expires_in": 300
}`

* * * * *

### **Register Face**

`POST /api/faces/register
Authorization: Bearer <token>

{
  "name": "Jane",
  "image_b64": "stub"
}

Response:
{
  "id": "uuid",
  "name": "Jane",
  "created_at": "2025-10-08T..."
}`

* * * * *

### **Verify Face**

`POST /api/faces/verify
Authorization: Bearer <token>

{
  "image_b64": "stub"
}

Response:
{
  "matches": [
    {"id": "uuid", "name": "Jane", "score": 0.9}
  ]
}`

* * * * *

🧩 Technology Stack
-------------------

| Category | Technology |
| --- | --- |
| **Web API** | FastAPI + Uvicorn |
| **Data Models** | Pydantic v2 |
| **Auth** | python-jose (JWT) |
| **Storage** | In-memory dict → PostgreSQL + pgvector (planned) |
| **Testing** | Pytest + HTTPX (planned) |
| **Lint/Security** | Ruff - pip-audit |
| **Packaging** | Hatchling (via pyproject.toml) |
| **CI/CD** | GitHub Actions (planned) |
| **Containerization** | Docker / Docker Compose (Phase 2) |

* * * * *

🧾 Developer Log --- Progress Tracker
-----------------------------------

| Date | Milestone | Description / Notes |
| --- | --- | --- |
| **2025-10-08** | Project initialized | Created folder structure, environment, and base FastAPI app. |
| **2025-10-08** | `/healthz` live | Confirmed working endpoint via Uvicorn. |
| **2025-10-08** | Auth MVP | `/auth/login`, `/auth/refresh`, and dummy tokens operational. |
| **2025-10-08** | Auth dependency added | Implemented `require_a_bearer_token` with header validation. |
| **2025-10-08** | Faces endpoints functional | `/faces/register` + `/faces/verify` return in-memory results. |
| **2025-10-09 (next)** | Packaging & Testing | Add `pyproject.toml`, tests, CI, and coverage. |
| **2025-10-10 (target)** | Docker + CI/CD Integration | Build pipeline + first release tag `v0.1.0`. |

* * * * *

🧱 Planned File Additions
-------------------------

| File | Purpose |
| --- | --- |
| `.gitignore` | Ignore `.venv`, `__pycache__`, build, coverage, and .env files |
| `pyproject.toml` | Project metadata and dependency management |
| `.github/workflows/ci.yml` | Continuous integration pipeline |
| `tests/test_health.py` | Health check test |
| `tests/test_auth.py` | Login and refresh token tests |
| `tests/test_faces.py` | Register and verify route tests |

* * * * *

🚦 Development Commands
-----------------------

`# Run locally
uvicorn src.faceapi.main:app --reload

# Run tests
pytest -q --maxfail=1 --disable-warnings

# Lint check
ruff check src/

# Security audit
pip-audit`

* * * * *

📋 Next Deliverables
--------------------

-   Add `pyproject.toml` with editable install

-   Implement test suite with `pytest`

-   Configure `ruff` and `pip-audit` in CI

-   Create `Dockerfile` and `.dockerignore`

-   Push to GitHub with initial CI workflow

* * * * *

📜 License
----------

To be added after **first stable release (v0.1.0)**.

* * * * *

✍️ Author
---------

**Oreste Twizeyimana**\
📍 Bydgoszcz, Poland\
💻 Full-stack Engineer - .NET + Python + Cybersecurity Enthusiast\
🔗 [GitHub: stere8](https://github.com/stere8?utm_source=chatgpt.com)

* * * * *

 `---
Would you like me to append a **"future feature backlog"** section too (listing stretch goals like face clustering, role-based access, and cloud metrics)?
It would make the README even more complete as a project evolution document.`