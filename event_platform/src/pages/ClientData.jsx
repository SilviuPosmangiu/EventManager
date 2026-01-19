import { useEffect } from 'react';
import { useState } from 'react';
import { Link } from 'react-router-dom';
import { getClientData } from '../api/clients';

export const ClientData = () => {
    const [clientData, setClientData] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const data = await getClientData();
                console.log('Client Data:', data);
                setClientData(data.client);
            } catch (error) {
                console.error('Error fetching client data:', error.response.data.detail);
                setError(error.response.data.detail || 'Error fetching client data');
                setClientData(null);
            }
        };

        fetchData();
    }, []);

    if (!clientData) {
        return (
            <div>
                {error && <p style={{ color: 'red' }}>{error}</p>}
            </div>
        );
    }
    return (
        <div>
            <h1>Client Data</h1>
            <div>
                <h2>{clientData.nume ? (clientData.prenume + " " + clientData.nume) : 'Missing name'}</h2>
                <p>Email: {clientData.email}</p>
                <h4>Social Links:</h4>
                {clientData.social_links && Object.keys(clientData.social_links).length > 0 && (
                    <div>
                        <ul>
                            {Object.entries(clientData.social_links).map(([platform, url]) => (
                                <li key={platform}>
                                    <strong>{platform}:</strong> <a href={url} target="_blank" rel="noopener noreferrer">{url}</a>
                                </li>
                            ))}
                            
                        </ul>
                        
                    </div>
                ) || <p>No social links available.</p>}
                <p>Public name: {clientData.prenume_public? "Yes" : "No"}</p>
                <p>Public last name: {clientData.nume_public? "Yes" : "No"}</p>
                <p>Public social links: {clientData.social_public? "Yes" : "No"}</p>
                <Link to="/my-tickets">MyTickets</Link><br/>
                <Link to="/update-client-data">Edit profile</Link><br/>
            </div>
        </div>
    );
}

export default ClientData;