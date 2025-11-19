from fastapi import Request, HTTPException
from cachetools import TTLCache
from time import time
from src.app.config.logger_config import logger

# Cache:
# Key: (client_ip, route)
# Value: (count, window_start_time, window_duration)
# Using a large TTL to prevent premature eviction, but we check window manually
rate_limit_cache = TTLCache(maxsize=100_000, ttl=3600)  # 1 hour max TTL

def get_client_ip(request: Request) -> str:
    ip = (
        request.headers.get("CF-Connecting-IP")
        or (request.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
        or (request.client.host if request.client else None)
    )
    if not ip:
        logger.error("Unable to determine client IP")
        raise HTTPException(status_code=400, detail="Unable to determine client IP")
    return ip

def rate_limiter(
    request: Request,
    limit: int = 10,       # max requests
    window: int = 60       # seconds
):
    """
    Per-IP + Per-Route rate limiting dependency.
    Example:
        - 10 requests per 60 seconds per IP per route
    """

    client_ip = get_client_ip(request)
    route_path = request.url.path

    logger.info(f"Rate limiting request: IP={client_ip}, Route={route_path}")

    key = (client_ip, route_path)
    current_time = time()

    # Get current entry or initialize
    entry = rate_limit_cache.get(key)
    
    if entry is None:
        # First request for this key
        count = 1
        window_start = current_time
        rate_limit_cache[key] = (count, window_start, window)
        logger.info(f"Request count initialized: IP={client_ip}, Route={route_path}, Count=1")
        return

    count, window_start, stored_window = entry

    # Check if window has expired
    if current_time - window_start >= window:
        # Window expired, reset counter
        count = 1
        window_start = current_time
        rate_limit_cache[key] = (count, window_start, window)
        logger.info(f"Window expired, reset count: IP={client_ip}, Route={route_path}, Count=1")
        return

    # Check if limit exceeded
    if count >= limit:
        logger.warning(f"Rate limit exceeded: IP={client_ip}, Route={route_path}, Count={count}")
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded. Allowed {limit} requests every {window} seconds."
        )

    # Increment count and store in cache
    count += 1
    rate_limit_cache[key] = (count, window_start, window)
    logger.info(f"Request count updated: IP={client_ip}, Route={route_path}, Count={count}")
