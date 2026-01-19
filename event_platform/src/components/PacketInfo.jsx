import { useEffect } from "react";
import { addTicketToClient } from "../api/clients";
import { getClientData } from "../api/clients";
import { useState } from "react";
import { deletePacket, getEventsByPacket } from "../api/events";
import EventInfo from "./EventInfo";
import { verifyToken } from "../api/auth";
import { useNavigate } from "react-router-dom";

const PacketInfo = ({ packet }) => {
    const [clientId, setClientId] = useState(null);
    const [error, setError] = useState(null);
    const [events, setEvents] = useState([]);
    const [user, setUser] = useState({});
    const navigate = useNavigate();

    useEffect(() => {
        const fetchClientData = async () => {
            try {
                const userData = await verifyToken();
                setUser(userData);
                if (userData && userData.role === 'client') {
                    const clientData = await getClientData();
                    setClientId(clientData._id);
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
                PachetID: packet.ID,
            };
            const response = await addTicketToClient(clientId, ticketData);
            console.log('Ticket purchased successfully:', response);
            alert('Ticket purchased successfully!');
        } catch (error) {
            console.error('Error purchasing ticket:', error.response.data.detail);
            setError('Error purchasing ticket: ' + error.response.data.detail);
        }
    };

    const viewEvents = async () => {
        if (events.length > 0) {
            setEvents([]);
            return;
        }
        try {
            const eventsData = await getEventsByPacket(packet.ID);
            setEvents(eventsData.evenimente);
            console.log('Events for packet:', eventsData);
        } catch (error) {
            console.error('Error fetching events for packet:', error.message);
            setError('Error fetching events: ' + error.message);
        }
    };

    return (
        <div style={{ border: '1px solid black', margin: '10px', padding: '10px' }}>
            <h2>{packet.nume}</h2>
            <p><strong>Event capacity:</strong> {packet.numarLocuri}</p>
            <p><strong>Location:</strong> {packet.locatie}</p>
            <p><strong>Description:</strong> {packet.descriere}</p>
            {packet.links["events"] && (
                <>
                    Events related to this packet <button onClick={viewEvents}>{events.length > 0 ? 'Hide' : 'View'}</button><br/>
                    {events.length > 0 && (
                        <ul>
                            {events.map((event) => (
                                <li key={event.eveniment.ID}>
                                    <EventInfo event={event.eveniment} />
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
            {user && user.role === 'event-owner' && user.sub === packet.ID_OWNER && (
                <>
                    <button onClick={() => navigate(`create-update-packet/${packet.ID}`)}>Edit Event</button><br/>
                    <button onClick={async () => {
                        try {
                            await deletePacket(packet.ID);
                            alert('Packet deleted successfully!');
                            window.location.reload();
                        } catch (error) {
                            console.error('Error deleting packet:', error.message);
                            setError('Error deleting packet: ' + error.message);
                        }
                    }}>Delete Packet</button><br/>
                </>
            )}
        </div>
    );
};

export default PacketInfo;