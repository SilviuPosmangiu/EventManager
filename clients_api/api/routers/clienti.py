from fastapi import APIRouter, Cookie, Depends, HTTPException, status

from clients_api.crud.operations import *
from clients_api.external.database import check_db_connection
from clients_api.external.hateoas import add_navigation_routes_client, add_navigation_routes_clients_list
from clients_api.external.gprc_client import verify_token
from clients_api.schemas.bilete import BiletCreate

base_url = '/api/clients-manager'

router = APIRouter(
    prefix=base_url,
    tags=['Clienti']
    )


@router.get(
        '/clients',
        summary="Get client by token"
        )
async def client_select_by_token(access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['admin', 'client']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view client data')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    if current_user['role'] == 'admin':
        all_clients = await get_all_clients()
        return add_navigation_routes_clients_list(all_clients, current_user)
    else:
        client = await get_client_by_email(current_user['email'])
        if client is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
        return add_navigation_routes_client(client, current_user)


@router.get(
        '/clients/{client_id}',
        summary="Get client by ID"
        )
async def client_select(client_id :str, access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'admin':
        raise HTTPException(status_code=403, detail='Insufficient permissions to view clients')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return add_navigation_routes_client(client, current_user)


# @router.get('/clients/{client_email}')
# async def client_select_by_email(client_email :str):
#     if not await check_db_connection():
#         raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
#     print("aici")
#     print(client_email)
#     client = await get_client_by_email(client_email)
#     if client is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
#     return client


@router.get(
        '/clients/{client_id}/tickets',
        summary="Get full tickets for a client"
        )
async def get_client_tickets(client_id :str, access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['client']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view client tickets')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if current_user['role'] == 'client' and current_user['email'] != client.email:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view other clients tickets')
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return get_client_full_tickets(client)


@router.post(
        '/clients',
        summary="Add a new client"
        )
async def add_client(client: Client, access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['admin', 'client']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to add clients')
    if current_user['role'] == 'client' and current_user['email'] != client.email:
        raise HTTPException(status_code=403, detail='Insufficient permissions to add other clients')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    search = await get_client_by_email(client.email)
    if search is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Client with this email already exists")
    new_client = await client.insert()
    return add_navigation_routes_client(new_client, current_user)


# @router.post('/clients/{client_id}/add-ticket/{ticket_id}')
# async def add_ticket_to_client(client_id :str, ticket_id :str):
#     if not await check_db_connection():
#         raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")


# @router.post('/clients/{client_id}/remove-ticket/{ticket_id}')
# async def remove_ticket_from_client(client_id :str, ticket_id :str):
#     if not await check_db_connection():
#         raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")

@router.post(
        '/clients/{client_id}/tickets',
        summary="Add a ticket to a client"
        )
async def add_ticket_to_client(client_id :str, ticket: BiletCreate, access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['client']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to add tickets to clients')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    if current_user['email'] != client.email:
        raise HTTPException(status_code=403, detail='Insufficient permissions to add tickets to other clients')
    resp = create_ticket(ticket)
    while resp.status_code == 409 and resp.json().get('detail') == 'Ticket with this code already exists':
        resp = create_ticket(ticket)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=resp.json().get('detail'))
    
    client.bilete.append(resp.json().get('bilet').get('COD'))
    await client.replace()
    return resp.json()

# @router.delete('/clients/{client_id}/tickets/{ticket_id}', status_code=status.HTTP_204_NO_CONTENT)
# async def remove_ticket_from_client(client_id :str, ticket_id :str):
#     if not await check_db_connection():
#         raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
#     client = await get_client_by_id(client_id)
#     if client is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
#     if ticket_id not in client.bilete:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ticket not found for this client")
#     resp = request_ticket_delete(ticket_id)
#     if resp.status_code != 200:
#         raise HTTPException(status_code=resp.status_code, detail=resp.json().get('detail'))
#     client.bilete.remove(ticket_id)
#     await client.replace()
    


@router.put(
        '/clients/{client_id}',
        summary="Update a client by ID"
        )
async def update_client(client_id :str, updated_client: Client, access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['admin', 'client']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to update clients')
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    old_client = await get_client_by_id(client_id)
    if old_client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    if current_user['role'] == 'client' and current_user['email'] != old_client.email:
        raise HTTPException(status_code=403, detail='Insufficient permissions to update other clients')
    updated_client.id = old_client.id
    updated_client.bilete = old_client.bilete
    await updated_client.replace()
    return add_navigation_routes_client(updated_client, current_user)


# @router.delete('/clients/{client_id}', status_code=status.HTTP_204_NO_CONTENT)
# async def delete_client(client_id :str):
#     if not await check_db_connection():
#         raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
#     client = await get_client_by_id(client_id)
#     if client is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
#     if len(client.bilete) > 0:
#         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Client has tickets assigned and cannot be deleted")
#     await client.delete()

