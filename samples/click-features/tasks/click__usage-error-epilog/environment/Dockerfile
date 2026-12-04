FROM python:3.12

# click at the task's base commit (8.5.1). All existing tests pass here.
RUN git clone https://github.com/pallets/click.git /app \
    && cd /app && git checkout --quiet cf19179e8e2fd54c601378cec9e0d21bb12b6fb1

WORKDIR /app
RUN pip install --no-cache-dir -e . pytest==8.4.1
