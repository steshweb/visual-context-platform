# Visual Context Platform

Visual Context Platform is an AI-powered knowledge base for working with collections of images.

The user uploads images to a collection, the platform extracts structured visual context, and the user can later search and chat with the collection. Answers include the images used as evidence.

## Project focus

The platform is designed as a maintainable, production-oriented application combining a modern web client, an independently deployable API, multimodal AI processing, semantic retrieval, and cloud infrastructure.

## Core workflow

```text
image
  -> metadata and EXIF
  -> thumbnail
  -> OCR and visual analysis
  -> objects, tags, and description
  -> embeddings
  -> retrieval
  -> grounded chat response
```

Unlike a temporary image chat, the platform preserves image context, searchability, collection history, and evidence for future questions.

## Planned MVP

- user registration and authentication;
- private image collections;
- image upload with thumbnails and processing status;
- OCR, metadata extraction, visual descriptions, objects, and tags;
- semantic and text search with pgvector;
- chat with a collection;
- answers with links to relevant evidence images;
- public deployment of the frontend and API.

## Technology stack

- **Frontend:** Angular, TypeScript, Angular Router, Reactive Forms, HttpClient;
- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy 2, Alembic, pytest;
- **Data:** Supabase PostgreSQL, pgvector, Supabase Storage;
- **AI and processing:** multimodal LLM, embeddings, Pillow, OCR, EXIF extraction;
- **Deployment:** separate Angular frontend and FastAPI API services.

## Repository structure

```text
visual-context-platform/
├── apps/
│   ├── api/       # FastAPI backend
│   └── web/       # Angular frontend
├── docs/          # Product and engineering documentation
└── README.md
```

## Documentation

- [Project specification](docs/project-specification.md) — product scope, user flows, requirements, and MVP boundaries;
- [Implementation plan](docs/implementation-plan.md) — incremental development stages and definition of done;
- [Architecture](docs/architecture.md) — system boundaries, data flow, and deployment model.

## Local development

The frontend and API are independent applications. Once dependencies are installed, run both with one command:

```bash
pnpm install
pnpm dev
```

Alternatively, run them separately with `pnpm dev:web` and `pnpm dev:api`.

The Angular application runs on `http://localhost:4200`. The API runs on `http://localhost:8000`; its health endpoint is `http://localhost:8000/api/health`.

## Status

The project is in the planning and foundation stage. The MVP will be implemented incrementally, keeping each stage small, testable, and reviewable.

## Security and configuration

Secrets and provider credentials are supplied through local `.env` files or deployment environment variables. They must never be committed to the repository.

## Git workflow

- `main` is the stable default branch and contains reviewed, runnable states;
- `development` is the active integration branch for ongoing work;
- feature branches may be created from `development` for isolated changes;
- changes are merged into `main` only after the relevant checks pass.
