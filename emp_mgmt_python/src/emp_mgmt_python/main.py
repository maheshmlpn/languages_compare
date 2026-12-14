import argparse
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from emp_mgmt_python.database import employee_db_context

from .api import employee_api


def create_app():

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        # Startup code
        employee_db_context.EmployeeDBContext().initialize_database()
        yield
        # Shutdown code (if needed)

    app = FastAPI(
            title="Employee Management System", 
            description="API for managing employees", version="1.0.0",
            lifespan=lifespan
        )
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--reload", action="store_true", help="Restart when source files change")
    args = parser.parse_args()

    uvicorn.run(
        "emp_mgmt_python.main:app",
        host="127.0.0.1",
        port=8000,
        reload=args.reload,
    )
