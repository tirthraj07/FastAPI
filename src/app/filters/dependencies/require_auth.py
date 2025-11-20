from fastapi import Request, HTTPException

async def require_auth(request: Request):
    if not getattr(request.state, "user", None):
        raise HTTPException(status_code=401, detail="Authentication required")
