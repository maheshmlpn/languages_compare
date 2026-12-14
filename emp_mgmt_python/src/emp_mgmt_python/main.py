import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api import employee_api


def create_app():
    app = FastAPI(title="Employee Management System", description="API for managing employees", version="1.0.0")
    app.include_router(employee_api.router)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app

app = create_app()


def main():
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
