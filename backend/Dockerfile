# ── Stage 1: Base ─────────────────────────────────────────────────
# This stage is shared by both development and production
FROM python:3.12-slim AS base

# Set our working directory inside the container
WORKDIR /app

# Install system-level libraries that Python packages need
# libpq-dev: Required for psycopg (PostgreSQL driver) to compile
# gdal-bin + libgdal-dev: Required for GeoPandas and GeoAlchemy2
#   (GDAL is a geospatial data library that handles coordinate transformations)
# git: Required by some Python packages during install
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gdal-bin \
    libgdal-dev \
    git \
    && rm -rf /var/lib/apt/lists/*
# The rm command clears apt's package cache to keep the image small

# Install Poetry (Python package manager)
RUN pip install poetry==1.8.3

# Tell Poetry: don't create a virtual environment (we're already in a container)
# and don't ask questions during install
ENV POETRY_NO_INTERACTION=1 \
    POETRY_VENV_IN_PROJECT=1

# Copy dependency files first (before copying code)
# Docker caches each step. If we copy code first, any code change
# would invalidate the cache and reinstall ALL packages every time.
# By copying pyproject.toml first, packages only reinstall when
# pyproject.toml changes -- which is rare.
COPY pyproject.toml poetry.lock* ./

# Install only production dependencies (no dev tools like pytest)
RUN poetry install --no-root --only main

# ── Stage 2: Development ──────────────────────────────────────────
# Inherits everything from base, adds dev dependencies
FROM base AS development

# Copy the actual source code
COPY . .

# Install dev dependencies too (pytest, black, ruff, mypy)
RUN poetry install

# ── Stage 3: Production ───────────────────────────────────────────
FROM base AS production

COPY . .

# Only install main dependencies (no test tools)
RUN poetry install --only main

# Run with multiple worker processes for concurrency
# 4 workers = handles 4 simultaneous requests
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]