#!/bin/sh
set -e

# Bring the schema up to date before starting the app
alembic upgrade head

exec "$@"
