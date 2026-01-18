import os
import grpc
from concurrent import futures
import time
import auth_api.generated.idm_service_pb2 as idm_service_pb2
import auth_api.generated.idm_service_pb2_grpc as idm_service_pb2_grpc
import jwt
import uuid
from datetime import datetime, timedelta
from auth_api.db.database import get_db
from auth_api.db.utilizatori import Utilizatori

SECRET_KEY = os.getenv("SECRETKEY", "your_secret_key")

blacklist = set()

class IDMServiceServicer(idm_service_pb2_grpc.IDMServiceServicer):
    def Authenticate(self, request, context):
        db_gen = get_db()
        db = next(db_gen, None)
        if db is None:
            context.abort(grpc.StatusCode.UNAVAILABLE, 'Database unavailable')
        try:
            user = db.query(Utilizatori).filter(Utilizatori.email == request.username).first()
            if not user or user.parola != request.password:
                context.abort(grpc.StatusCode.UNAUTHENTICATED, 'Invalid credentials')

            jti = str(uuid.uuid4())
            payload = {
                'iss': 'http://auth_api:50051',
                'sub': str(user.id),
                'username': user.email,
                'role': user.rol,
                'jti': jti,
                'exp': int(time.time()) + 3600  # 3600 seconds = 1 hour
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
            return idm_service_pb2.AuthResponse(token_val=token)
        except Exception as e:
            context.abort(grpc.StatusCode.INTERNAL, f'Internal error: {e.details()}')
        finally:
            db_gen.close()
    

    def ValidateToken(self, request, context):
        token = request.token_val
        if token in blacklist:
            return idm_service_pb2.TokenValidationResponse(expired=True)
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            return idm_service_pb2.TokenValidationResponse(expired=False, sub=int(payload['sub']), role=payload['role'])
        except jwt.ExpiredSignatureError:
            blacklist.add(token)
            return idm_service_pb2.TokenValidationResponse(expired=True)
        except jwt.InvalidTokenError:
            blacklist.add(token)
            return idm_service_pb2.TokenValidationResponse(expired=True)


    def RevokeToken(self, request, context):
        token = request.token_val
        if token in blacklist:
            return idm_service_pb2.TokenRevokeResponse()
        try:
            blacklist.add(token)
            return idm_service_pb2.TokenRevokeResponse()
        except Exception as e:
            context.abort(grpc.StatusCode.INTERNAL, f'Internal error: {e}')

    
    def Register(self, request, context):
        db_gen = get_db()
        db = next(db_gen, None)
        if db is None:
            context.abort(grpc.StatusCode.UNAVAILABLE, 'Database unavailable')
        try:
            existing_user = db.query(Utilizatori).filter(Utilizatori.email == request.username).first()
            if existing_user:
                print("exista deja user")
                context.abort(grpc.StatusCode.ALREADY_EXISTS, 'User already exists')

            new_user = Utilizatori(
                email=request.username,
                parola=request.password,
                rol='client'
            )
            if request.admin_token != "":
                if request.admin_token in blacklist:
                    context.abort(grpc.StatusCode.PERMISSION_DENIED, 'Invalid admin token')
                payload = jwt.decode(request.admin_token, SECRET_KEY, algorithms=['HS256'])
                if payload.get('role') != 'admin':
                    context.abort(grpc.StatusCode.PERMISSION_DENIED, 'Invalid admin token')

                new_user.rol = 'event-owner'
            
            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            jti = str(uuid.uuid4())
            payload = {
                'iss': 'http://auth_api:50051',
                'sub': str(new_user.id),
                'username': new_user.email,
                'role': new_user.rol,
                'jti': jti,
                'exp': int(time.time()) + 3600  # 3600 seconds = 1 hour
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
            return idm_service_pb2.AuthResponse(token_val=token)
        except (jwt.InvalidTokenError, jwt.ExpiredSignatureError):
            blacklist.add(request.admin_token)
            context.abort(grpc.StatusCode.PERMISSION_DENIED, 'Invalid admin token')
        except Exception:
            context.abort(grpc.StatusCode.INTERNAL, f'Internal error')
        finally:
            db_gen.close()

    
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    idm_service_pb2_grpc.add_IDMServiceServicer_to_server(IDMServiceServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC server started on port 50051")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == '__main__':
    serve()