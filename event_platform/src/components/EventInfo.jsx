import { useEffect } from "react";
import { addTicketToClient } from "../api/clients";
import { getClientData } from "../api/clients";
import { getPacketsByEvent } from "../api/events";
import PacketInfo from "./PacketInfo";
import { useState } from "react";


const EventInfo = ({ event }) => {
    const [clientId, setClientId] = useState(null);
    const [error, setError] = useState(null);
    const [packets, setPackets] = useState([]);

    useEffect(() => {
        const fetchClientData = async () => {
            try {
                const clientData = await getClientData();
                setClientId(clientData._id);
            } catch (error) {
                console.error('Error fetching client data:', error.message);
                setError('Error: ' + error.message);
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
            <button onClick={handleBuyTicket}>Buy</button><br/>
        </div>
    );
};

export default EventInfo;