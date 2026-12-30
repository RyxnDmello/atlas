# ======================================================
# ====================[ DOCKERFILE ]====================
# ======================================================

FROM python:3.14.11-slim@sha256:4f5e968fa5626f4e8cd05b669f930d985d25643c98017d71e4a013f42c5debe0

# ======================================================
# ===================[ ENVIRONMENT ]====================
# ======================================================

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV HF_HOME=/opt/huggingface

# ======================================================
# =====================[ INSTALL ]======================
# ======================================================

WORKDIR /server

RUN apt-get update \
    && apt-get install -y --no-install-recommends libglib2.0-0 libgl1 libxcb1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt requirements-cpu.txt constraints.txt ./

RUN python -m pip install --no-cache-dir -c constraints.txt pip==26.3.1 setuptools==84.2.1 wheel==0.48.0 \
    && python -m pip install --no-cache-dir -c constraints.txt -r requirements-cpu.txt -r requirements.txt \
    && python -m pip check

# ======================================================
# ======================[ CACHE ]=======================
# ======================================================

RUN docling-tools models download layout tableformer rapidocr \
    --rapidocr-backend-lang onnxruntime:ch

COPY app/schemas/constants.py /tmp/atlas_constants.py

RUN python -c "import sys; sys.path.insert(0, '/tmp'); from atlas_constants import EmbeddingConstants; from transformers import AutoTokenizer; from FlagEmbedding import BGEM3FlagModel; config = EmbeddingConstants(); AutoTokenizer.from_pretrained(config.EMBEDDING_MODEL); BGEM3FlagModel(config.EMBEDDING_MODEL, use_fp16=config.EMBEDDING_USE_FP16)"

ENV DOCLING_ARTIFACTS_PATH=/root/.cache/docling/models
ENV HF_HUB_OFFLINE=1

# ======================================================
# ======================[ SERVE ]=======================
# ======================================================

COPY app ./app
COPY alembic.ini .
COPY migrations ./migrations

ARG PORT

ENV PORT=$PORT

EXPOSE ${PORT}

CMD ["sh", "-c", "exec uvicorn app.main:app --host 0.0.0.0 --port \"$PORT\""]
