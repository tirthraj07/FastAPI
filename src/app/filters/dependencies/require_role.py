from fastapi import Request, HTTPException


def require_role(role: str):
    async def wrapper(request: Request):
        user = getattr(request.state, "user", None)
        if not user:
            raise HTTPException(status_code=401, detail="Authentication required")

        # This assumes that the roles are stored in the user object as a list of strings
        # If the roles are stored in a different format, you may need to adjust this
        roles = user.get("roles", [])
        if role not in roles:
            raise HTTPException(status_code=403, detail="Forbidden")
    return wrapper
