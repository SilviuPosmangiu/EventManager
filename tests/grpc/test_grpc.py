#!/usr/bin/env python3
"""Simple gRPC client script to test the running IDMService.

Usage:
  python tests/grpc/test_grpc.py --host localhost --port 50051 \
      --username alice@example.com --password s3cr3t

Requires: grpcio, pyjwt
"""

import argparse
import sys
import grpc
import jwt

import auth_api.generated.idm_service_pb2 as idm_pb2
import auth_api.generated.idm_service_pb2_grpc as idm_grpc


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--host", default="localhost", help="gRPC server host")
    p.add_argument("--port", default=50051, type=int, help="gRPC server port")
    p.add_argument("--username", default="alice@example.com")
    p.add_argument("--password", default="s3cr3t")
    args = p.parse_args()

    target = f"{args.host}:{args.port}"
    channel = grpc.insecure_channel(target)
    stub = idm_grpc.IDMServiceStub(channel)

    print(f"Connecting to {target}...")

    try:
        print("Authenticating...")
        auth_resp = stub.Authenticate(idm_pb2.AuthRequest(username=args.username, password=args.password))
        token = auth_resp.token_val
        print("Authentication succeeded. Token:")
        print(token)

        # decode token without verifying signature to inspect claims
        try:
            payload = jwt.decode(token, options={"verify_signature": False})
            print("Token payload (unverified):", payload)
        except Exception as e:
            print("Could not decode token payload:", e)

        print("Validating token...")
        val = stub.ValidateToken(idm_pb2.TokenRequest(token_val=token))
        print(f"ValidateToken: expired={val.expired}, sub={getattr(val, 'sub', None)}, role={getattr(val, 'role', None)}")

        print("Revoking token...")
        stub.RevokeToken(idm_pb2.TokenRequest(token_val=token))
        print("Token revoked.")

        print("Validating token after revoke...")
        val2 = stub.ValidateToken(idm_pb2.TokenRequest(token_val=token))
        print(f"ValidateToken (post-revoke): expired={val2.expired}")

    except grpc.RpcError as e:
        print(f"gRPC error: {e.code()} - {e.details()}")
        sys.exit(2)


if __name__ == "__main__":
    main()
