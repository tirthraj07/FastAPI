import time
from fastapi import Request
from loguru import logger

async def logging_middleware(request: Request, call_next):
    start = time.time()

    response = await call_next(request)

    duration = time.time() - start
    rid = getattr(request.state, "request_id", "no-id")

    logger.info(f"[{rid}] {request.method} {request.url.path} completed in {duration:.4f}s")

    # add duration header (optional)
    response.headers["X-Response-Time"] = f"{duration:.4f}s"

    return response
