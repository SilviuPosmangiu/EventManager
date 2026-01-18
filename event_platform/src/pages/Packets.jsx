import { all } from "axios";
import { getAllPackages } from "../api/events";
import PacketInfo from "../components/PacketInfo";
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";


const Packets = () => {
    const [allPackets, setAllPackets] = useState([]);
    const [pageNumber, setPageNumber] = useState(1);
    const [itemsPerPage, setItemsPerPage] = useState(10);
    const [availableTickets, setAvailableTickets] = useState(null);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchEvents = async () => {
            try {
                const results = await getAllPackages(pageNumber, itemsPerPage, availableTickets);
                setAllPackets(results.pachete);
                console.log('Packets:', results);
            } catch (error) {
                console.error('Error fetching packets:', error.message);
            }
        };

        fetchEvents();
    }, [pageNumber, itemsPerPage, availableTickets]);
    
    return (
        <div>
            <h1>Packets Page</h1>
            <div>

                <h4>Filter Packets</h4>
                Available Tikets: <input
                    type="text"
                    placeholder="Search by available tickets"
                    value={availableTickets || ''}
                    onChange={(e) => setAvailableTickets(e.target.value)}
                /><br/>
                Items per page: <input
                    type="number"
                    value={itemsPerPage}
                    onChange={(e) => setItemsPerPage(parseInt(e.target.value, 10))}
                /><br/>
                Page Number: <input
                    type="number"
                    value={pageNumber}
                    onChange={(e) => setPageNumber(parseInt(e.target.value, 10))}
                />
                {pageNumber > 1 && (
                    <button onClick={() => setPageNumber(pageNumber - 1)}>Prev</button>
                )}
                {allPackets.length === itemsPerPage && (
                    <button onClick={() => setPageNumber(pageNumber + 1)}>Next</button>
                )}
                
            </div><br/>

            <ul>
                <li>
                    <strong>New Packet: </strong><button onClick={() => navigate('/create-update-packet')}>Add</button>
                </li>
                {allPackets.map((packet) => (
                    <li key={packet.pachet.ID}>
                        <PacketInfo packet={packet.pachet} />
                    </li>
                ))}
            </ul>
        </div>
    )
}

export default Packets;