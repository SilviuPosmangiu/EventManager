import { useEffect } from "react";
import { getTicketsByClient, getClientData } from "../api/clients";
import { verifyToken } from "../api/auth";
import { useState } from "react";
import EventInfo from "../components/EventInfo";
import PacketInfo from "../components/PacketInfo";

const MyTickets = () => {
    const [user, setUser] = useState({});
    const [allMyTickets, setAllMyTickets] = useState([]);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchTickets = async () => {
            try {
                const userData = await verifyToken();
                if (userData && userData.role !== 'client') {
                    console.error('Access denied. Only clients can view their tickets.');
                    setError('Access denied. Only clients can view their tickets.');
                    return;
                }
                setUser(userData);
                const clientData = await getClientData();
                const tickets = await getTicketsByClient(clientData.client._id);
                setAllMyTickets(tickets);
                console.log('My Tickets:', tickets);
            } catch (error) {
                console.error('Error fetching my tickets:', error.message);
                setError('Error fetching my tickets: ' + error.message);
            }
        };

        fetchTickets();
    }, []);

    if (error) {
        return <div style={{ color: 'red' }}>Error: {error}</div>;
    }

    return (
        <div>
            <h1>My Tickets Page</h1>
            <ul>
                {allMyTickets.map((item, index) => (
                    <li key={index}>
                        {item.eveniment ? (
                            <EventInfo event={item.eveniment} ticket={item.bilet} />
                        ) : item.pachet ? (
                            <PacketInfo packet={item.pachet} ticket={item.bilet} />
                        ) : (
                            <p>Unknown ticket type</p>
                        )}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default MyTickets;