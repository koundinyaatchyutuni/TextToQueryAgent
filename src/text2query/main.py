"""FastAPI application factory and lifespan.

TODO(S1-T02): create_app() that builds the FastAPI app and includes api.routes.
TODO(S1-T04): lifespan context manager: open the DB pool on startup, close on shutdown.
TODO(S2-T06): register exception handlers from core.errors.
TODO(S5-T04/T05): set up logging, metrics and tracing here.
Expose a module-level `app = create_app()` for uvicorn.
"""
