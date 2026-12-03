# Project Specification

## 1. Product overview

Visual Context Platform is a private, user-owned knowledge base for image collections. It converts uploaded images into searchable visual knowledge and provides a grounded assistant that answers questions using the relevant images and their extracted context.

## 2. Goals

### Product goals

- make a collection of images searchable through natural language;
- preserve visual context after the upload session ends;
- provide answers with clear evidence images;
- support multiple private collections per user;
- create a foundation for future visual AI features.

### Engineering goals

- maintain a clear separation between the Angular client and the backend API;
- use modular, testable Python/FastAPI application boundaries;
- apply secure authentication, resource ownership, and private storage access;
- integrate multimodal AI, embeddings, retrieval, and pgvector behind replaceable provider interfaces;
- support reliable local development, automated testing, observability, and independent deployment;
- keep the architecture extensible without introducing unnecessary infrastructure complexity.

## 3. User experience

1. A user registers or signs in.
2. The user creates an image collection.
3. The user uploads one or more images.
4. The API stores originals and thumbnails in Supabase Storage.
5. A processing pipeline extracts metadata, OCR, descriptions, objects, tags, and embeddings.
6. The UI shows processing progress and the resulting gallery.
7. The user opens the collection chat or search view.
8. The API retrieves relevant images and context for each query.
9. The LLM generates an answer grounded in the retrieved context.
10. The UI displays the answer and the images used as evidence.

## 4. Example questions

- What objects are present in these images?
- Which images contain a car?
- Find images containing the text `Main Street`.
- Which photos are visually similar?
- What do these images have in common?
- How are these photos different?
- Show images related to the kitchen.

## 5. MVP scope

### Included

- registration, login, logout, token refresh, and protected resources;
- private collections with basic CRUD operations;
- image upload with file validation and signed URLs;
- original files and thumbnails in Supabase Storage;
- metadata and processing status in PostgreSQL;
- OCR, EXIF extraction, image normalization, and multimodal analysis;
- structured image context validated with Pydantic;
- embeddings and similarity search through pgvector;
- collection conversations and persisted messages;
- evidence image references in search and chat responses.

### Explicitly excluded from the first MVP

- face recognition;
- video processing;
- precise geolocation inference;
- multi-user collaboration and organizations;
- processing thousands of images;
- multi-agent orchestration;
- Celery, Redis, Kafka, and separate microservices;
- advanced analytics and reporting.

## 6. Main domain entities

### User

Stores account identity and password hash.

### RefreshSession

Stores a hashed refresh token, its owner, expiration, revocation state, and creation time.

### Collection

Belongs to one user and groups related image assets and conversations.

### ImageAsset

Stores collection ownership, storage paths, filename, MIME type, size, dimensions, metadata, and processing status.

### ImageContext

Stores the generated description, OCR text, objects, tags, embedding, and model information for an image.

### Conversation and Message

Store a user's chat history for a collection, including retrieved image references used to ground an answer.

## 7. Initial API surface

```text
POST /auth/register       POST /auth/login
POST /auth/refresh        POST /auth/logout
GET  /auth/me

POST   /collections
GET    /collections
GET    /collections/{collection_id}
PATCH  /collections/{collection_id}
DELETE /collections/{collection_id}

POST /collections/{collection_id}/images
GET  /collections/{collection_id}/images
GET  /images/{image_id}
POST /images/{image_id}/process

POST /collections/{collection_id}/search
POST /collections/{collection_id}/chat
GET  /collections/{collection_id}/conversations
GET  /conversations/{conversation_id}/messages
```

The endpoint names and payloads may evolve during implementation. The API contract should remain independent from the Angular application.

## 8. Authentication and ownership

- use short-lived access tokens and rotated refresh tokens;
- hash passwords with Argon2 or bcrypt;
- store refresh-token hashes rather than raw refresh tokens;
- revoke refresh sessions on logout;
- protect every collection, image, and conversation with ownership checks;
- never store long-lived browser credentials in local storage;
- load secrets and token configuration from environment variables.

## 9. Processing pipeline

```text
upload
  -> validate file
  -> store original
  -> create thumbnail
  -> extract EXIF and technical metadata
  -> run OCR
  -> request structured visual analysis
  -> generate embedding
  -> persist ImageContext
  -> mark processing complete
```

The initial implementation may use a controlled FastAPI background task or async workflow. Processing status must be persisted so a worker-based implementation can be introduced later without changing the public API.

## 10. Success criteria

The MVP is successful when an authenticated user can upload a small image collection, wait for processing to complete, ask a natural-language question, and receive an answer grounded in relevant images with visible evidence references.
