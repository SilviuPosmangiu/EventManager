from events_api.schemas.evenimente import EvenimentOut, EvenimentResponse, EvenimentHATEOAS
from events_api.schemas.pachete import PachetOut, PachetResponse, PachetHATEOAS
from events_api.schemas.bilete import BiletOut, BiletResponse, BiletHATEOAS
from events_api.schemas.join_pe import JoinOut, JoinResponse, JoinHATEOAS
from events_api.models.join_pe import Join_pe


base_url = '/api/event-manager'

def add_navigation_routes_event(event: EvenimentOut, current_user: dict = None):
    filtered_links = {
        'self' : {'href' : f'{base_url}/events/{event.ID}'},
        'parent' : {'href' : f'{base_url}/events'},
        'packets' : {'href' : f'{base_url}/events/{event.ID}/event-packets'},
    }
    if current_user:
        if current_user.get("role") == "event-owner":
            filtered_links.update({
                'create' : {'href' : f'{base_url}/events', 'type' : 'POST'}
            })
            if event.ID_OWNER == current_user.get("sub"):
                filtered_links.update({
                    'update' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'PUT'},
                    'delete' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'DELETE'},
                    'tickets' : {'href' : f'{base_url}/events/{event.ID}/tickets'}
                })
    event_out = EvenimentOut.from_orm(event)
            
    resp = EvenimentHATEOAS(**event_out.dict(), 
                             links=filtered_links
                             )
    return EvenimentResponse(eveniment = resp)

def add_navigation_routes_packet(packet: PachetOut, current_user: dict = None):
    filtered_links = {
        'self' : {'href' : f'{base_url}/event-packets/{packet.ID}'},
        'parent' : {'href' : f'{base_url}/event-packets'},
        'events' : {'href' : f'{base_url}/event-packets/{packet.ID}/events'}
        }
    if current_user:
        if current_user.get("role") == "event-owner":
            filtered_links.update({
                'create' : {'href' : f'{base_url}/event-packets/', 'type' : 'POST'}
            })
            if packet.ID_OWNER == current_user.get("sub"):
                filtered_links.update({
                    'update' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'PUT'},
                    'delete' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'DELETE'},
                    'add-event' : {'href' : f'{base_url}/event-packets/{packet.ID}/events', 'type' : 'POST'},
                    'tickets' : {'href' : f'{base_url}/event-packets/{packet.ID}/tickets'}
                })
    packet_out = PachetOut.from_orm(packet)

    resp = PachetHATEOAS(**packet_out.dict(), 
                             links=filtered_links
                             )
    return PachetResponse(pachet = resp)


def add_navigation_routes_ticket(ticket: BiletOut, current_user: dict = None):
    filtered_links = {
        'self' : {'href' : f'{base_url}/tickets/{ticket.COD}'},
        'parent' : {'href' : f'{base_url}/tickets'}
        }
    if current_user:
        if current_user.get("role") == "event-owner":
            filtered_links.update({
                'update' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'PUT'},
                'delete' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'DELETE'},
                'create' : {'href' : f'{base_url}/tickets', 'type' : 'POST'}
            })
            
    ticket_out = BiletOut.from_orm(ticket)
    resp = BiletHATEOAS(**ticket_out.dict(), 
                             links=filtered_links)
    return BiletResponse(bilet = resp)


def add_navigation_routes_join(join: Join_pe):
    join_out = JoinOut.from_orm(join)
    resp = JoinHATEOAS(**join_out.dict(),
                       links={
                           'parent' : {'href' : f'{base_url}/event-pakets/{join.PachetID}/events'},
                           'delete' : {'href' : f'{base_url}/event-pakets/{join.PachetID}/events/{join.EvenimentID}', 'type' : 'DELETE'}
                           })
    return JoinResponse(join = resp)
