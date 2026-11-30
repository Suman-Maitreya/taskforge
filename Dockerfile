# TaskForge in a container: same Python and libraries everywhere, so builds are repeatable.
#   docker build -t taskforge .
#   docker run --rm -v "$PWD/out:/app/out" taskforge build --target targets/shopapp
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
# Fail the image build if TaskForge's own tests do not pass.
RUN python -m pytest -q tests

ENTRYPOINT ["python", "-m", "taskforge"]
CMD ["--help"]
