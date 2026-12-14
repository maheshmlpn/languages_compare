import argparse
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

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

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc):
        return JSONResponse(
            status_code=422,
            content={"message": "Invalid request data : " + str(exc)},
        )

    @app.exception_handler(HTTPException)
    async def global_exception_handler(request, exc):
        return JSONResponse(
            status_code=exc.status_code,
            content={"message": exc.detail},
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
