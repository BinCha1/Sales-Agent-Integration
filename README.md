# Shopify Sales Agent Integration

Modular e-commerce integration platform for syncing Shopify products with Elasticsearch and providing a searchable interface.

## Features
- **Shopify Sync**: Real-time product synchronization via webhooks.
- **Elasticsearch**: Powerful full-text search and filtering capabilities.
- **Multi-tenant Support**: Capability to handle multiple Shopify stores.
- **Modern UI**: Clean frontend built with vanilla JS and CSS.
- **Developer Friendly**: Uses `uv` for lightning-fast dependency management.

## Tech Stack
- **FastAPI**: High-performance Python web framework.
- **Elasticsearch**: Distributed search engine.
- **Uvicorn**: ASGI server performance.
- **Pydantic**: Data validation using Python type hints.

## Getting Started

### Prerequisites
- Python 3.12+
- Docker & Docker Compose
- [uv](https://github.com/astral-sh/uv) (recommended)

### Installation
1. Clone the repository.
2. Copy `.env.example` to `.env` and fill in your credentials.
   ```bash
   cp .env.example .env
   ```
3. Install dependencies:
   ```bash
   uv sync
   ```
4. Start the application with Docker Compose:
   ```bash
   docker-compose up -d
   ```

### Running Locally
To run the FastAPI server locally without Docker:
```bash
uv run uvicorn app.main:app --reload
```

## Testing
Run the test suite using `pytest`:
```bash
uv run pytest
```

## License
MIT
