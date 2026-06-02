from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
import jwt
from datetime import datetime, timedelta, timezone

router = APIRouter()

# In a production app, use a secure secret key and hashing for passwords
SECRET_KEY = "SECRET_KEY"
ALGORITHM = "HS256"

@router.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # In a real app, you would verify the username and password against the DB
    if form_data.username != "user" or form_data.password != "password":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    
    # Create a dummy token
    access_token_expires = timedelta(minutes=30)
    to_encode = {"sub": form_data.username, "exp": datetime.now(timezone.utc) + access_token_expires}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return {"access_token": encoded_jwt, "token_type": "bearer"}
