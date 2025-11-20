from fastapi import Request
from src.app.config.jwt_validator import OAuth2ResourceServer, TokenValidationError
from src.app.config.app_config import app_config
from loguru import logger


oauth2 = OAuth2ResourceServer(
    issuer=app_config["security"]["issuer"],
    audience=app_config["security"]["audience"]
)

async def auth_middleware(request: Request, call_next):
    logger.info(f"Auth middleware called for request: {request.url.path}")
    auth_header = request.headers.get("Authorization")

    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]

        try:
            claims = await oauth2.validate_token(token)
            request.state.user = claims
            logger.info(f"Claims: {claims}")
            logger.debug(f"Token validated successfully for user: {claims.get('sub', 'unknown')}")
        except TokenValidationError as e:
            request.state.user = None
            logger.warning(f"Token validation failed: {e}")
        except Exception as e:
            request.state.user = None
            logger.error(f"Unexpected error during token validation: {e}")
    else:
        request.state.user = None
    logger.info(f"Auth middleware completed for request: {request.url.path}")
    return await call_next(request)
