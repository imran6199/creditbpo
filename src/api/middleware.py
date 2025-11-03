# src/api/middleware.py
import os
from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from jwt import PyJWTError

JWT_SECRET = os.environ.get("AI_API_JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = os.environ.get("AI_API_JWT_ALG", "HS256")

http_bearer = HTTPBearer(auto_error=False)

def jwt_auth(credentials: HTTPAuthorizationCredentials = Security(http_bearer)):
    if not credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    token = credentials.credentials
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        # payload validation can be extended (roles, scopes)
        return payload
    except PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
