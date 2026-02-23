# File Storage Service

A production-style File Storage Service implemented with Clean Architecture principles.

This project demonstrates:
- Object-Oriented Design in Python
- Clean Architecture
- Dependency Inversion
- Repository Pattern
- Strategy Pattern (multiple storage backends)
- Unit and Integration testing
- Linting, static typing, CI

The goal of this project is educational: to build a backend service following professional engineering standards.

---

## 🚀 Features (v1)

- Upload file
- Download file
- Delete file
- File metadata management
- Pluggable storage backends:
  - Local filesystem
  - In-memory storage (for testing)

---

## 🏗 Architecture

The project follows Clean Architecture:

```

presentation  →  application  →  domain
↓
infrastructure

```

### Layers:

- **domain** — business rules and core models
- **application** — use cases and orchestration
- **infrastructure** — filesystem, repositories, external services
- **presentation** — API layer (FastAPI, planned)

---

## 📦 Project Structure

```

file-storage-service/
│
├── src/filestore/
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   └── presentation/
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── pyproject.toml
└── README.md

````

---

## 🛠 Installation

Clone repository:

```bash
git clone https://github.com/tanvartdinov/file-storage-service.git
cd file-storage-service
````

Create virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install project in editable mode:

```bash
pip install -e .
```

---

## 🧪 Running Tests

```bash
pytest
```

With coverage:

```bash
pytest --cov=filestore
```

---

## 🔍 Linting & Formatting

```bash
ruff check .
ruff format .
```

---

## 📌 Tech Stack

* Python 3.12+
* pytest
* ruff
* mypy (planned)
* GitHub Actions (planned)

---

## 📚 Educational Goals

This project is built to practice:

* Designing layered architecture
* Writing testable code
* Applying SOLID principles
* Separating business logic from frameworks
* Building production-style Python backend projects

---

## 📝 License

MIT