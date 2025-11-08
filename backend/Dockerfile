FROM python:3.11-slim
WORKDIR /app

COPY requirements.txt ./
# upgrade pip first to get a modern resolver
RUN python -m pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

COPY app ./app
ENV PORT=8000
EXPOSE 8000
CMD [ "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" ]
