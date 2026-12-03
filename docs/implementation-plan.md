# Implementation Plan

The project will be developed through vertical, reviewable increments. Each stage should leave the repository in a runnable state and should add tests appropriate to the new behavior.

## Stage 0 — Repository foundation

- initialize the monorepo structure;
- create the Angular and FastAPI applications;
- configure package and Python tooling;
- add environment examples and local development instructions;
- add formatting, linting, type checking, and test commands;
- expose a basic API health endpoint.

**Done when:** both applications start locally and the frontend can reach the API health endpoint.

## Stage 1 — Backend foundation and database

- configure application settings with environment validation;
- add SQLAlchemy models and Alembic migrations;
- connect to Supabase PostgreSQL;
- add a database health check;
- define the initial domain model and repository boundaries.

**Done when:** migrations run against a local or Supabase database and the API has a tested database connection.

## Stage 2 — Authentication

- implement user registration and login;
- hash passwords securely;
- issue short-lived access tokens and rotated refresh tokens;
- implement logout and refresh-session revocation;
- add the current-user dependency;
- build Angular auth screens and route protection.

**Done when:** a user can register, sign in, restore a session, access protected routes, and log out.

## Stage 3 — Collections

- implement collection create, list, view, update, and delete operations;
- enforce collection ownership;
- add Angular collection list and detail screens;
- add API and frontend validation.

**Done when:** each user can manage only their own collections from the UI.

## Stage 4 — Image upload and storage

- configure a private Supabase Storage bucket;
- validate MIME type, file size, and upload limits;
- persist image records;
- generate thumbnails;
- issue signed URLs;
- build the Angular upload flow and gallery.

**Done when:** a user can upload images to a collection and view the originals and thumbnails securely.

## Stage 5 — Image processing pipeline

- add processing states and failure handling;
- extract EXIF and technical metadata;
- normalize images and generate thumbnails;
- integrate OCR;
- integrate the multimodal LLM through a provider interface;
- validate structured analysis with Pydantic;
- persist descriptions, objects, tags, and OCR text.

**Done when:** uploaded images move through a visible processing lifecycle and produce stored visual context.

## Stage 6 — Embeddings and retrieval

- add an embedding provider interface;
- generate embeddings for image context;
- enable pgvector storage and similarity queries;
- implement text search over OCR and generated descriptions;
- return top-k results with evidence metadata.

**Done when:** a natural-language query returns relevant images from the selected collection.

## Stage 7 — Collection chat

- create conversations and persist messages;
- retrieve relevant images before each LLM request;
- build a grounded prompt with image context;
- return answer text and evidence image IDs;
- handle provider errors, timeouts, and rate limits;
- add the Angular chat screen.

**Done when:** a user can ask questions about a collection and see an answer with the images used to support it.

## Stage 8 — Hardening and deployment

- add integration and critical end-to-end tests;
- improve loading, empty, and error states;
- add structured logging and request correlation;
- document API and environment configuration;
- deploy Angular and FastAPI separately;
- connect production Supabase services;
- add a demo walkthrough and screenshots to the README.

**Done when:** the public deployment is usable, documented, and reproducible from a clean checkout.

## Future extensions

- image-to-image search;
- duplicate detection and automatic grouping;
- image comparison and region highlighting;
- timeline and map views;
- visual reports;
- background workers and batch processing;
- support for larger collections;
- additional AI providers.
