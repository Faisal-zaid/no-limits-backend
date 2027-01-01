# How to run No Limit Brands

## You need
- Docker with Docker Compose
- Node.js and npm (for the frontend)

## 1. Set up (first time only)
    cd ~/Projects/no-limits-backend
    cp .env.example .env        # skip if you already have .env

Fill in `.env`:
- `SECRET_KEY`: required. Generate one with `openssl rand -hex 32`.
- `ADMIN_USERNAME`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`: your admin login.
- `CLOUDINARY_*`: needed for image uploads.
- `MPESA_*`: needed for payments.

Locally, `.env.docker` overrides `DATABASE_URL` and `REDIS_URL`.

## 2. Start the backend
    docker compose up -d --build

This starts Postgres, Redis and the API, runs migrations and adds the seed data.

- API: http://localhost:8000
- Docs: http://localhost:8000/docs

## 3. Start the frontend
    cd ~/Projects/no-limit-frontend
    npm install

Put `NEXT_PUBLIC_API_URL=http://localhost:8000` in `.env.local`, then:

    npm run dev

Open http://localhost:3000.

## Logins
- Customer: `test_customer` / `Test1234!` (local only)
- Admin: the values from your `.env`

## Everyday commands
    docker compose ps              # is it running?
    docker compose logs -f api     # logs
    docker compose up -d --build   # after changing code
    docker compose down            # stop, data is kept
    docker compose down -v         # stop and DELETE the local database

## If it will not start
- "port is already allocated": something else uses 8000. Run `docker ps`, or start with
  `API_PORT=8010 docker compose up -d` and point the frontend at 8010.
- "SECRET_KEY is not set": add it to `.env`.

## Limits
- Unpaid orders are cancelled and their stock released after 30 minutes
  (checked at the next checkout or payment). Change with `RESERVATION_MINUTES`.
- Customer images can be at most 5 MB.

## M-Pesa
`MPESA_CALLBACK_URL` must be public and end in `/mpesa/callback`, without a `?`.
The app adds its own secret token. Locally, use a tunnel.
