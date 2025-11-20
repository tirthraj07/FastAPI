from fastapi import Request

async def security_headers_middleware(request: Request, call_next):
    response = await call_next(request)

    # Prevent clickjacking
    response.headers["X-Frame-Options"] = "DENY"

    # Prevent MIME sniffing
    response.headers["X-Content-Type-Options"] = "nosniff"

    # Basic XSS protection
    response.headers["X-XSS-Protection"] = "1; mode=block"

    # Prevent browser from sending referrer info unnecessarily
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    # Restrict powerful APIs (camera, microphone, geolocation, etc.)
    response.headers["Permissions-Policy"] = (
        "accelerometer=(), camera=(), geolocation=(), gyroscope=(), "
        "magnetometer=(), microphone=(), payment=(), usb=()"
    )

    # Modern cross-origin protections
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"

    # Strict Transport Security (HTTPS only)
    # Only enable this in HTTPS environments (not localhost)
    # response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"

    # OPTIONAL: Content Security Policy (HIGHLY recommended)
    # This prevents inline scripts and restricts external sources.
    # Modify according to your frontend setup.
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "img-src 'self' data: https:; "
        "style-src 'self' 'unsafe-inline'; "
        "script-src 'self'; "
        "font-src 'self' data:; "
        "connect-src 'self'; "
        "frame-ancestors 'none'; "
        "object-src 'none';"
    )

    return response
