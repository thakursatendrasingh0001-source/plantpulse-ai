FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY plantpulse ./plantpulse
RUN pip install --no-cache-dir .
RUN mkdir -p /app/models /app/data
EXPOSE 8000
CMD ["uvicorn", "plantpulse.main:app", "--host", "0.0.0.0", "--port", "8000"]
