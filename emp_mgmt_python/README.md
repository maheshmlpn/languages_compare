# Employee Management API

## Setup

Install the project and its dependencies:

```powershell
uv sync
```

## Run

Start the API with the project command:

```powershell
-- prod
uv run emp-mgmt-python 

-- dev
uv run emp-mgmt-python --reload
uv run --with debugpy  emp-mgmt-python --reload
```

## debug in vs code

```powershell

"configurations": [
        {
            "name": "Python Debugger: FastAPI",
            "type": "debugpy",
            "request": "launch",
            "module": "uvicorn",
            "args": [
                "emp_mgmt_python.main:app",
                "--reload"
            ],
            "jinja": true
        }
    ]

```

## Swagger page

http://127.0.0.1:8000/doc
http://127.0.0.1:8000/redoc
http://127.0.0.1:8000/openapi.json 


The server listens on `127.0.0.1:8000` by default. Interactive API documentation is available at <http://127.0.0.1:8000/docs>, and the OpenAPI schema is at <http://127.0.0.1:8000/openapi.json>.

| Setting | Default |
| --- | --- |
| Host | `127.0.0.1` (local machine only) |
| Port | `8000` |
| Auto-reload | Disabled |

For development, run Uvicorn directly to enable auto-reload or override the host and port:

```powershell
uv run uvicorn emp_mgmt_python.main:app --reload --host 127.0.0.1 --port 8000
```

Change `--port` to use another port. Use `--host 0.0.0.0` only when the server needs to accept connections from other devices on the network.

The employee endpoint is `GET /api/v1/emp/get_employees`.



# Build docker image

```powershell
docker build -t emp_mgmt_python -f Dockerfile .
```

# Run docker container

## Run in terminal

```powershell
docker run --rm -p 8080:8000 emp_mgmt_python
```

<img width="1874" height="788" alt="image" src="https://github.com/user-attachments/assets/e3c9f95d-a285-44a1-afaf-6538a36f5098" />


