from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from datetime import timedelta
from app.auth import create_access_token, decode_access_token
from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter()
security = HTTPBearer()

# Demo user
fake_users_db = {
    "admin": {"username": "admin", "full_name": "Admin Demo", "email": "admin@example.com", "password": "password123"}
}

# Schemas
class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

# Routes
@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest):
    user = fake_users_db.get(body.username)
    if not user or body.password != user["password"]:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(data={"sub": body.username}, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "bearer"}

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = decode_access_token(token)
    username = payload.get("sub")
    if username is None or username not in fake_users_db:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = fake_users_db[username]
    return {"username": user["username"], "full_name": user["full_name"], "email": user["email"]}

@router.get("/protected")
def protected_route(current_user: dict = Depends(get_current_user)):
    return {"message": f"Hello {current_user['full_name']}, this is a protected endpoint.", "user": current_user}

@router.get("/ping")
def ping():
    return {"status": "ok"}
