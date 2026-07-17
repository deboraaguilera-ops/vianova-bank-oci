#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f .env ]]; then
  echo "Falta .env. Ejecuta: cp .env.example .env"
  exit 1
fi

docker compose down || true
docker compose build
docker compose up -d

echo
docker compose ps
echo
echo "Logs recientes:"
docker compose logs --tail=30
