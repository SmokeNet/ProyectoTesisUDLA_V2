FROM python:3.14-slim-trixie
RUN groupadd --system app && useradd --system --gid app --home-dir /app app
RUN pip install --no-cache-dir fastapi==0.137.1 uvicorn==0.49.0
WORKDIR /app
COPY --chown=app:app app.py /app/app.py
USER app
EXPOSE 8080
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080", "--no-server-header"]
