# Start from an image that already has Python
FROM python:3.12-slim

# Add uv, which installs the libraries
COPY --from=ghcr.io/astral-sh/uv:0.12.20 /uv /bin/uv

WORKDIR /app

# Install the libraries first, so Docker can reuse this step when only the code changes
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project

# Copy the code and the data
COPY etl.py sales.csv ./

# Run the pipeline when the container starts
CMD [".venv/bin/python", "etl.py"]
