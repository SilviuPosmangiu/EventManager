from clients_api.schemas.client import ClientOut, ClientResponse, ClientHATEOAS, ClientListResponse
from clients_api.schemas.bilete import BiletBase
from clients_api.models.client import Client


base_url = '/api/clients-manager'


def add_navigation_routes_client(client: Client, current_user: dict = None):
    filtered_links = {
        'self': {'href': f'{base_url}/clients/{client.id}'},
        'parent': {'href': f'{base_url}/clients'},
        'tickets': {'href': f'{base_url}/clients/{client.id}/tickets'},
    }
    
    if current_user:
        # Admin can perform all operations
        if current_user.get("role") == "admin":
            filtered_links.update({
                'create': {'href': f'{base_url}/clients', 'type': 'POST'},
                'update': {'href': f'{base_url}/clients/{client.id}', 'type': 'PUT'},
                'delete': {'href': f'{base_url}/clients/{client.id}', 'type': 'DELETE'},
            })
        # Client can only modify their own profile
        elif current_user.get("role") == "client":
            if current_user.get("email") == client.email:
                filtered_links.update({
                    'update': {'href': f'{base_url}/clients/{client.id}', 'type': 'PUT'},
                })
    
    client_out = ClientOut(
        id=str(client.id),
        email=client.email,
        prenume=client.prenume,
        nume=client.nume,
        prenume_public=client.prenume_public,
        nume_public=client.nume_public,
        social_links=client.social_links or {},
        social_public=client.social_public
    )
    
    resp = ClientHATEOAS(**client_out.model_dump(), links=filtered_links)
    return ClientResponse(client=resp)


def add_navigation_routes_clients_list(clients: list, current_user: dict = None):
    filtered_links = {
        'self': {'href': f'{base_url}/clients'},
    }
    
    if current_user and current_user.get("role") == "admin":
        filtered_links.update({
            'create': {'href': f'{base_url}/clients', 'type': 'POST'},
        })
    
    clients_list = []
    for client in clients:
        client_response = add_navigation_routes_client(client, current_user)
        clients_list.append(client_response)
    
    return ClientListResponse(clients=clients_list, links=filtered_links)


