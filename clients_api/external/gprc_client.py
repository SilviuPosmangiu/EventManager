# grpc_client/idm_client.py
from fastapi import Cookie, HTTPException, status
import grpc
import os

import jwt
from clients_api.external.proto import idm_service_pb2, idm_service_pb2_grpc

class InvalidCredentialsError(Exception):
    pass

class AuthServiceUnavailableError(Exception):
    pass

AUTH_SERVICE_URL = os.getenv("AUTH_SERVICE_URL", "auth_api:50051")

def get_idm_channel():
    return grpc.insecure_channel(AUTH_SERVICE_URL)

class IDMClient:
    def __init__(self):
        self.channel = get_idm_channel()
        self.stub = idm_service_pb2_grpc.IDMServiceStub(self.channel)

    def authenticate(self, email: str, password: str) -> str:
        try:
            response = self.stub.Authenticate(
                idm_service_pb2.AuthRequest(username=email, password=password)
            )
            return response.token_val

        except grpc.RpcError as e:
            if e.code() == grpc.StatusCode.UNAUTHENTICATED:
                raise InvalidCredentialsError(e.details())
            if e.code() == grpc.StatusCode.UNAVAILABLE:
                raise AuthServiceUnavailableError(e.details())
            raise AuthServiceUnavailableError("Auth service unavailable")
        
    
    def register(self, email: str, password: str, admin_token: str = None) -> str:
        try:
            request = idm_service_pb2.RegisterRequest(
                username=email,
                password=password,
                admin_token=admin_token if admin_token else ""
            )
            response = self.stub.Register(request)
            return response.token_val

        except grpc.RpcError as e:
            if e.code() in [grpc.StatusCode.ALREADY_EXISTS, grpc.StatusCode.PERMISSION_DENIED]:
                raise InvalidCredentialsError(e.details())
            if e.code() == grpc.StatusCode.UNAVAILABLE:
                raise AuthServiceUnavailableError(e.details())
            raise AuthServiceUnavailableError("Auth service unavailable")


    def validate_token(self, token: str) -> dict:
        try:
            request = idm_service_pb2.TokenRequest(token_val=token)
            response = self.stub.ValidateToken(request)

            return {
                "sub": response.sub,
                "role": response.role,
                "expired": response.expired
            }
        except grpc.RpcError as e:
            raise AuthServiceUnavailableError("Auth service unavailable")
        

    def revoke_token(self, token: str) -> None:
        try:
            request = idm_service_pb2.TokenRequest(token_val=token)
            self.stub.RevokeToken(request)
        except grpc.RpcError as e:
            raise AuthServiceUnavailableError("Auth service unavailable")
        

idm_client = IDMClient()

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