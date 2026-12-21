FROM node:22.19.0-bookworm-slim AS node
FROM python:3.12-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.9.5 /uv /usr/local/bin/uv
COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -s /usr/local/lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
    && ln -s /usr/local/lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx

ENV DEBIAN_FRONTEND=noninteractive \
    LANG=C.UTF-8 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl git jq unzip zip poppler-utils libreoffice \
    fonts-noto-cjk fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

RUN uv pip install --system --no-cache \
    openpyxl==3.1.5 xlsxwriter==3.2.0 pandas==2.2.3 numpy==2.1.3 \
    python-docx==1.1.2 python-pptx==1.0.2 pypdf==5.1.0 pdfplumber==0.11.4 \
    pillow==11.0.0 lxml==5.3.0 requests==2.32.3 matplotlib==3.9.2

COPY task_folder/ /workspace/task_folder/
RUN mkdir -p /workspace/output
WORKDIR /workspace
