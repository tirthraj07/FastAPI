from authlib.jose import JsonWebToken
from authlib.jose.errors import BadSignatureError, ExpiredTokenError, JoseError
import httpx
import time
import asyncio
from typing import Optional
from loguru import logger


class TokenValidationError(Exception):
    pass


class OAuth2ResourceServer:
    def __init__(self, issuer: str, audience: str, timeout: int = 10):
        normalized_issuer = issuer.rstrip("/")
        self.issuer = normalized_issuer
        self.accepted_issuers = {normalized_issuer, f"{normalized_issuer}/"}
        self.audience = audience
        self.timeout = timeout
        self.jwk_uri: Optional[str] = None
        self.jwks: Optional[dict] = None
        self.last_refresh = 0
        self.jwt = JsonWebToken(["RS256", "HS256"])
        self._refresh_lock: Optional[asyncio.Lock] = None
        self._http_client: Optional[httpx.AsyncClient] = None
        self._metadata_loaded = False

    async def _get_refresh_lock(self) -> asyncio.Lock:
        if self._refresh_lock is None:
            self._refresh_lock = asyncio.Lock()
        return self._refresh_lock

    async def _get_http_client(self) -> httpx.AsyncClient:
        if self._http_client is None:
            self._http_client = httpx.AsyncClient(timeout=self.timeout)
        return self._http_client

    async def _load_metadata(self):
        try:
            discover_url = f"{self.issuer}/.well-known/openid-configuration"
            client = await self._get_http_client()
            response = await client.get(discover_url)
            response.raise_for_status()
            data = response.json()
            self.jwk_uri = data.get("jwks_uri")
            if not self.jwk_uri:
                raise TokenValidationError("JWKS URI not found in OpenID configuration")
            await self._refresh_keys()
            self._metadata_loaded = True
        except httpx.HTTPError as e:
            logger.error(f"Failed to load OpenID metadata from {discover_url}: {e}")
            raise TokenValidationError(f"Failed to load OpenID configuration: {e}")
        except KeyError as e:
            logger.error(f"Invalid OpenID configuration response: missing {e}")
            raise TokenValidationError(f"Invalid OpenID configuration: missing {e}")

    async def _refresh_keys(self):
        if not self.jwk_uri:
            raise TokenValidationError("JWKS URI not initialized")

        lock = await self._get_refresh_lock()
        async with lock:
            try:
                client = await self._get_http_client()
                response = await client.get(self.jwk_uri)
                response.raise_for_status()
                self.jwks = response.json()
                self.last_refresh = time.time()
                logger.info("JWKS keys refreshed successfully")
            except httpx.HTTPError as e:
                logger.error(f"Failed to refresh JWKS from {self.jwk_uri}: {e}")
                raise TokenValidationError(f"Failed to refresh JWKS keys: {e}")

    async def validate_token(self, token: str):
        if not self._metadata_loaded or not self.jwks:
            await self._load_metadata()

        claims_options = {
            "iss": {"essential": True, "values": list(self.accepted_issuers)},
            "aud": {"essential": True, "values": [self.audience]}
        }

        try:
            claims = self.jwt.decode(token, self.jwks, claims_options=claims_options)
            claims.validate()
        except BadSignatureError:
            logger.warning("Token signature validation failed, attempting key refresh")
            await self._refresh_keys()
            try:
                claims = self.jwt.decode(token, self.jwks, claims_options=claims_options)
                claims.validate()
            except (BadSignatureError, JoseError) as e:
                logger.error(f"Token validation failed after key refresh: {e}")
                raise TokenValidationError("Invalid token signature")
        except ExpiredTokenError:
            raise TokenValidationError("Token expired")
        except JoseError as e:
            logger.error(f"JWT validation error: {e}")
            raise TokenValidationError(f"Token validation failed: {e}")

        return claims

    async def close(self):
        if self._http_client:
            await self._http_client.aclose()
            self._http_client = None
