FROM python:3.12-slim

RUN pip install --no-cache-dir uv==0.13.5

WORKDIR /environs

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app

ENV PATH="/environs/.venv/bin:$PATH"

EXPOSE 8000

CMD ["fastapi", "run", "app/main.py", "--port", "8000"]
