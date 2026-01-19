import { useEffect } from "react";
import { addTicketToClient } from "../api/clients";
import { getClientData } from "../api/clients";
import { getPacketsByEvent } from "../api/events";
import PacketInfo from "./PacketInfo";
import { useState } from "react";
import { verifyToken } from "../api/auth";
import { Navigate } from "react-router-dom";
import { useNavigate } from "react-router-dom";
import { deleteEvent } from "../api/events";


const EventInfo = ({ event }) => {
    const [user, setUser] = useState({});
    const [clientId, setClientId] = useState(null);
    const [error, setError] = useState(null);
    const [packets, setPackets] = useState([]);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchClientData = async () => {
            try {
                const userData = await verifyToken();
                setUser(userData);
                if (userData && userData.role === 'client') {
                    const clientData = await getClientData();
                    setClientId(clientData.client._id);
                }
            } catch (error) {
                if (!userData) {
                    setUser({
                        role: 'guest',
                        sub: -1
                    });
                }
                else{
                    console.error('Error fetching client data:', error.message);
                    setError('Error: ' + error.response?.data?.detail || error.message);
                }
            }
        };

        fetchClientData();
    }, []);

    const handleBuyTicket = async () => {
        if (!clientId) {
            setError('Client ID not available.');
            return;
        }

        try {
            const ticketData = {
                EvenimentID: event.ID,
            };
            const response = await addTicketToClient(clientId, ticketData);
            console.log('Ticket purchased successfully:', response);
            alert('Ticket purchased successfully!');
        } catch (error) {
            console.error('Error purchasing ticket:', error.message);
            setError('Error purchasing ticket: ' + error.message);
        }
    };

    const viewPackets = async () => {
        if (packets.length > 0) {
            setPackets([]);
            return;
        }
        try {
            const packetsData = await getPacketsByEvent(event.ID);
            setPackets(packetsData.pachete);
            console.log('Packets for event:', packetsData);
        } catch (error) {
            console.error('Error fetching packets for event:', error.message);
            setError('Error fetching packets: ' + error.message);
        }
    };

    return (
        <div style={{ border: '1px solid black', margin: '10px', padding: '10px' }}>
            <h2>{event.nume}</h2>
            <p><strong>Type: {event.tip}</strong></p>
            <p><strong>Event capacity:</strong> {event.numarLocuri}</p>
            <p><strong>Location:</strong> {event.locatie}</p>
            <p><strong>Description:</strong> {event.descriere}</p>
            {event.links["packets"] && (
                <>
                    Packets containing this event <button onClick={viewPackets}>{packets.length > 0 ? 'Hide' : 'View'}</button><br/>
                    {packets.length > 0 && (
                        <ul>
                            {packets.map((packet) => (
                                <li key={packet.pachet.ID}>
                                    <PacketInfo packet={packet.pachet} />
                                </li>
                            ))}
                        </ul>
                    )}
                </>
            )}
            {error && <p style={{ color: 'red' }}>{error}</p>}
            {user && user.role === 'client' && (
                <>
                    <button onClick={handleBuyTicket}>Buy</button><br/>
                </>
            )}
            {user && user.role === 'event-owner' && user.sub === event.ID_OWNER && (
                <>
                    <button onClick={() => navigate(`/create-update-event/${event.ID}`)}>Edit Event</button><br/>
                    <button onClick={async () => {
                        try {
                            await deleteEvent(event.ID);
                            alert('Event deleted successfully!');
                            window.location.reload();
                        } catch (error) {
                            console.error('Error deleting event:', error.message);
                            setError('Error deleting event: ' + error.message);
                        }
                    }}>Delete Event</button><br/>
                </>
            )}
        </div>
    );
};

export default EventInfo;