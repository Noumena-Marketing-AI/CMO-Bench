FROM python:3.12-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.9.5 /uv /usr/local/bin/uv

ENV DEBIAN_FRONTEND=noninteractive \
    LANG=C.UTF-8 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates poppler-utils poppler-data libreoffice \
    fonts-noto-cjk fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

RUN uv pip install --system --no-cache \
    openpyxl==3.1.5 python-docx==1.1.2 python-pptx==1.0.2 \
    pypdf==5.1.0 pdfplumber==0.11.4 pillow==11.0.0 lxml==5.3.0 requests==2.32.3

RUN mkdir -p /tests /logs/verifier
COPY . /tests/
RUN chmod +x /tests/test.sh
WORKDIR /tests
