import { useEffect, useState } from "react";
import { verifyToken } from "../api/auth";
import { getClientData } from "../api/clients";
import ClientInfo from "../components/ClientInfo";
import { Navigate } from "react-router-dom";


const AdminDashboard = () => {
    const [user, setUser] = useState(null);
    const [allClients, setAllClients] = useState([]);

    useEffect(() => {
        const fetchData = async () => {
            try {
                let response = await verifyToken();
                if (response.role !== 'admin') {
                    Navigate('/');
                    return;
                }
                setUser({
                    id: response.sub,
                    role: response.role
                });
                response = await getClientData();
                setAllClients(response.clients);
                console.log('All Clients:', response);
            } catch (error) {
                console.error('Error verifying token:', error.message);
                Navigate('/');
            }
        }
        
        fetchData();
    }, []);

    return (
        <div>
            <h1>Admin Dashboard</h1>
            <h3>All Clients</h3>
            <ul>
                {allClients.map((client) => (
                    <li key={client.client._id}>
                        <ClientInfo client={client.client} />
                    </li>
                ))}
            </ul>
        </div>
    )
}

export default AdminDashboard;