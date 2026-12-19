# ==========================================
# Stage 1: Builder (Official Python + uv)
# ==========================================
# Uses Astral's official image with Python 3.15 and uv pre-installed
FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim AS builder


# Compile Python bytecode (.pyc) for faster startup
# and copy files instead of hardlinking across Docker layers
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

# Set the working directory inside the builder container
WORKDIR /app

# Copy lockfiles first so Docker caches dependencies unless they change
COPY pyproject.toml uv.lock ./

# Install third-party packages into /app/.venv (excluding dev tools)
RUN uv sync --frozen --no-install-project --no-dev

# Copy your FastAPI application source code
COPY . .

# Install your local project into .venv as a standard (non-editable) package
RUN uv sync --frozen --no-dev --no-editable


# ==========================================
# Stage 2: Runtime (Clean Python 3.15 slim image)
# ==========================================
# Matches the exact Debian base (trixie-slim) without uv bundled in
FROM python:3.15-slim-trixie

# Set the working directory for the runtime container
WORKDIR /app

# Create a non-root user and group for security
RUN groupadd --system appuser && useradd --system --gid appuser appuser

# Copy the virtual environment and app code from Stage 1 with non-root ownership
COPY --from=builder --chown=appuser:appuser /app /app

# Add the virtual environment's bin folder to PATH so uvicorn runs directly
ENV PATH="/app/.venv/bin:$PATH"

# Switch to the non-root user
USER appuser

# Document the port FastAPI listens on
EXPOSE 8000

# Start FastAPI on all network interfaces
CMD ["uvicorn", "emp_mgmt_python.main:app", "--host", "0.0.0.0", "--port", "8000"]