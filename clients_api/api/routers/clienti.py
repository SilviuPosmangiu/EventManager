from fastapi import APIRouter, Depends, HTTPException, status

from clients_api.crud.operations import *
from clients_api.external.database import check_db_connection

base_url = '/api/clients-manager'

router = APIRouter(
    prefix=base_url,
    tags=['Clienti']
    )

@router.get('/clients/{client_id}')
async def client_select(client_id :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return client


@router.get('/clients/{client_email}')
async def client_select_by_email(client_email :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    print(client_email)
    client = await get_client_by_email(client_email)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return client


@router.get('/clients/{client_id}/tickets')
async def get_client_tickets(client_id :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    return get_client_full_tickets(client)


@router.post('/clients')
async def add_client(client: Client):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    search = await get_client_by_email(client.email)
    if search is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Client with this email already exists")
    new_client = await client.insert()
    return new_client


@router.post('/clients/{client_id}/add-ticket/{ticket_id}')
async def add_ticket_to_client(client_id :str, ticket_id :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")


@router.post('/clients/{client_id}/remove-ticket/{ticket_id}')
async def remove_ticket_from_client(client_id :str, ticket_id :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")


@router.put('/clients/{client_id}')
async def update_client(client_id :str, updated_client: Client):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    old_client = await get_client_by_id(client_id)
    if old_client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    updated_client.id = old_client.id
    await updated_client.replace()
    return updated_client


@router.delete('/clients/{client_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_client(client_id :str):
    if not await check_db_connection():
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Database connection error")
    client = await get_client_by_id(client_id)
    if client is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client not found")
    await client.delete()

