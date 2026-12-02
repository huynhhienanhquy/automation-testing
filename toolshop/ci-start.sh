#!/usr/bin/env bash
set -euo pipefail

export COMPOSE_FILE="${COMPOSE_FILE:-toolshop/compose.yml}"
compose=(docker compose --project-name toolshop-qa)
"${compose[@]}" up -d --pull missing
"${compose[@]}" exec -T laravel-api php artisan migrate --seed --force

curl -fsS --retry 30 --retry-delay 2 --retry-all-errors --max-time 10 "${API_URL}/status"
curl -fsS --retry 30 --retry-delay 2 --retry-all-errors --max-time 10 "${BASE_URL}/" > /dev/null

# Confirm that the application has data after seeding.
curl -fsS --max-time 10 "${API_URL}/products" | python -c \
  'import json, sys; sys.exit(0 if json.load(sys.stdin)["data"] else "Toolshop catalog is empty")'
