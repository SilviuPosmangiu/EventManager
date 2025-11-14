from events_api.schemas.evenimente import EvenimentOut, EvenimentResponse, EvenimentHATEOAS
from events_api.schemas.pachete import PachetOut, PachetResponse, PachetHATEOAS
from events_api.schemas.bilete import BiletOut, BiletResponse, BiletHATEOAS
from events_api.schemas.join_pe import JoinOut, JoinResponse, JoinHATEOAS
from events_api.models.join_pe import Join_pe


base_url = '/api/event-manager'

def add_navigation_routes_event(event: EvenimentOut):
    event_out = EvenimentOut.from_orm(event)
    resp = EvenimentHATEOAS(**event_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/events/{event.ID}'},
                                 'parent' : {'href' : f'{base_url}/events'},
                                 'update' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'POST'},
                                 'packets' : {'href' : f'{base_url}/events/{event.ID}/event-packets'},
                                 'tickets' : {'href' : f'{base_url}/events/{event.ID}/tickets'}
                                 })
    return EvenimentResponse(eveniment = resp)

def add_navigation_routes_packet(packet: PachetOut):
    packet_out = PachetOut.from_orm(packet)
    resp = PachetHATEOAS(**packet_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/event-packets/{packet.ID}'},
                                 'parent' : {'href' : f'{base_url}/event-packets'},
                                 'update' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'POST'},
                                 'events' : {'href' : f'{base_url}/event-packets/{packet.ID}/events'},
                                 'add-event' : {'href' : f'{base_url}/event-packets/{packet.ID}/events', 'type' : 'POST'},
                                 'tickets' : {'href' : f'{base_url}/event-packets/{packet.ID}/tickets'}
                                 })
    return PachetResponse(pachet = resp)


def add_navigation_routes_ticket(ticket: BiletOut):
    ticket_out = BiletOut.from_orm(ticket)
    resp = BiletHATEOAS(**ticket_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/tickets/{ticket.COD}'},
                                 'parent' : {'href' : f'{base_url}/tickets'},
                                 'update' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'POST'}
                                 })
    return BiletResponse(bilet = resp)


def add_navigation_routes_join(join: Join_pe):
    join_out = JoinOut.from_orm(join)
    resp = JoinHATEOAS(**join_out.dict(),
                       links={
                           'parent' : {'href' : f'{base_url}/event-pakets/{join.PachetID}/events'},
                           'delete' : {'href' : f'{base_url}/event-pakets/{join.PachetID}/events/{join.EvenimentID}', 'type' : 'DELETE'}
                           })
    return JoinResponse(join = resp)
