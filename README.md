# cwtest-daletapi

Local-first MVP for retrieving Dalet Pyramid data through a chat-style
interface.

## Setup

Create local configuration:

```sh
cp .env.example .env
```

Edit `.env` and set your Dalet API key plus local app password.

Start the app with Docker:

```sh
docker compose up --build
```

Open:

```text
http://localhost:3000
```

Backend health check:

```text
http://localhost:8000/health
```

## Project Structure

```text
backend/    FastAPI app
frontend/   Next.js app
scripts/    start and stop scripts
docs/       planning and project documentation
```

## Documentation

See [docs/PLANNING.md](docs/PLANNING.md).
