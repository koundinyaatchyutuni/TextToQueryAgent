# TODO(S6-T02): multi-stage build
#   stage 1: install deps with uv into a venv
#   stage 2: python:3.12-slim, copy venv + src, non-root user, HEALTHCHECK, CMD uvicorn
