FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt "psycopg[binary]>=3.1"
COPY app ./app
ENV PDF_DIR=/data/pdfs DATABASE_URL=sqlite:////data/notices.db
VOLUME /data
EXPOSE 8000
# One worker keeps the built-in digest scheduler simple; the once-a-day guard makes more workers safe too.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers"]
