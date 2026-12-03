# Architecture

## System boundaries

The application uses a monorepo with two independently deployable applications:

```text
Browser
   |
   | HTTPS/REST
   v
apps/web (Angular)
   |
   | REST API
   v
apps/api (FastAPI modular application)
   |                    |
   |                    +--> LLM and embedding providers
   |
   +--> Supabase PostgreSQL + pgvector
   |
   +--> Supabase Storage
```

The frontend never connects directly to PostgreSQL or the AI provider. Provider credentials and storage service credentials remain on the backend.

## Repository layout

```text
visual-context-platform/
├── apps/
│   ├── api/       # Python/FastAPI application
│   └── web/       # Angular application
├── docs/          # Product and engineering documentation
├── .env.example
└── README.md
```

Additional shared packages should be added only when there is a concrete reuse case. The first version does not need a complex workspace tool or microservice split.

## Backend boundaries

The backend should evolve as a modular monolith with boundaries for:

- configuration and health;
- authentication and users;
- collections;
- image assets and storage;
- image processing;
- AI providers;
- embeddings and retrieval;
- conversations and chat.

Business logic should depend on provider interfaces rather than concrete LLM, OCR, or storage SDKs wherever practical. This keeps integrations replaceable and makes unit testing possible.

## Data flow

1. The API validates the authenticated user's ownership and the uploaded file.
2. The original image is stored in Supabase Storage.
3. The database stores the image record and processing status.
4. The processing workflow creates a thumbnail and extracts visual context.
5. Context and embeddings are persisted in PostgreSQL.
6. A search request embeds the query and retrieves relevant records from the collection.
7. A chat request sends only the selected context and images to the LLM.
8. The response contains answer text and evidence image references.

## Deployment model

- Angular is deployed as a separate static site or web service.
- FastAPI is deployed as a separate web service.
- Supabase provides PostgreSQL, pgvector, and object storage.
- Environment variables are configured independently for local and hosted environments.
- Secrets are never committed to GitHub.

## Initial scaling decision

The first MVP uses a controlled async workflow or FastAPI background task for image processing. Redis, Celery, Kafka, and separate workers are intentionally postponed until the workload requires them. Persisted processing states keep that future migration compatible with the API.
