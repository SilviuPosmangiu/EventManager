from fastapi import APIRouter, Cookie, HTTPException, Response, status
import jwt
from auth_gateway_api.schemas import AuthRequest
from auth_gateway_api.gprc_client import IDMClient, InvalidCredentialsError, AuthServiceUnavailableError

idm_client = IDMClient()

base_url = '/api/auth-gateway'

router = APIRouter(
        prefix=base_url,
        tags=["Auth Gateway"]
        )


def verify_token(access_token: str = Cookie(default=None)):
    if not access_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="No auth token provided")
    try:
        validation_result = idm_client.validate_token(access_token)
        if validation_result["expired"]:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired or invalid")
        payload = jwt.decode(access_token, options={"verify_signature": False})
        return {
            "sub": validation_result["sub"],
            "role": validation_result["role"],
            "email": payload["username"]
        }
    except AuthServiceUnavailableError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Auth service unavailable")
    

@router.post("/login", status_code=status.HTTP_200_OK)
def authenticate(auth_request: AuthRequest, response:Response):
    try:
        token = idm_client.authenticate(auth_request.email, auth_request.password)
        response.set_cookie(key="access_token", value=token, httponly=True, samesite="lax", path="/", max_age=3600)
        return {"message": "Authentication successful"}
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except AuthServiceUnavailableError as e:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e))
    

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(auth_request: AuthRequest, response:Response, access_token: str = Cookie(default=None)):
    try:
        if access_token:
            current_user = verify_token(access_token)
            if current_user["role"] != "admin":
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"You are logged in as a {current_user['role']}")
            token = idm_client.register(auth_request.email, auth_request.password, admin_token=access_token)
        else:
            token = idm_client.register(auth_request.email, auth_request.password)
            response.set_cookie(key="access_token", value=token, httponly=True, samesite="lax", path="/", max_age=3600)
        return {"message": "Registration successful"}
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except AuthServiceUnavailableError as e:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e))
    

@router.post("/logout", status_code=status.HTTP_200_OK)
def logout(response:Response, access_token: str = Cookie(default=None)):
    try:
        if access_token:
            idm_client.revoke_token(access_token)
            response.delete_cookie(key="access_token", path="/")
        return {"message": "Logout successful"}
    except AuthServiceUnavailableError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Auth service unavailable")
    

@router.get("/validate-token", status_code=status.HTTP_200_OK)
def validate_token(response:Response, access_token: str = Cookie(default=None)):
    try:
        if not access_token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="No auth token provided")
        
        validation_result = idm_client.validate_token(access_token)
        if validation_result["expired"]:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired or invalid")
        
        return {
            "sub": validation_result["sub"],
            "role": validation_result["role"]
        }
    except AuthServiceUnavailableError:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Auth service unavailable")