import { useEffect } from 'react';
import { useState } from 'react';
import { getClientData, updateClientData } from '../api/clients';

export const UpdateClientData = () => {
    const [clientData, setClientData] = useState(null);
    const [error, setError] = useState(null);
    const [newPlatform, setNewPlatform] = useState('');
    const [newUrl, setNewUrl] = useState('');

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

    const addSocialLink = (platform, url) => {
        setClientData({
            ...clientData,
            social_links: {
                ...clientData.social_links,
                [platform]: url
            }
        });
    };

    const removeSocialLink = (platform) => {
        const updatedLinks = { ...clientData.social_links };
        delete updatedLinks[platform];
        setClientData({
            ...clientData,
            social_links: updatedLinks
        });
    };

    const saveChanges = async () => {
        console.log('Saving changes:', clientData);
        try {
            const response = await updateClientData(clientData._id, clientData);
        } catch (error) {
            console.error('Error updating client data:', error.message);
            setError(error.response?.data?.detail || 'Error updating client data');
        }
    }

    if (!clientData) {
        return (
            <div>
                {error && <p style={{ color: 'red' }}>{error}</p>}
            </div>
        );
    }
    return (
        <div>
            <h1>Update Client Data</h1>
            <div>
                Name: <input value={clientData.prenume ? clientData.prenume : ''} onChange={(e) => setClientData({...clientData, prenume: e.target.value})} /><br/>
                Last name: <input value={clientData.nume ? clientData.nume : ''} onChange={(e) => setClientData({...clientData, nume: e.target.value})} /><br/>
                Email: <input value={clientData.email} onChange={(e) => setClientData({...clientData, email: e.target.value})} /><br/>
                <h4>Social Links:</h4>
                {
                    <div>
                        <ul>
                            {Object.entries(clientData.social_links).map(([platform, url]) => (
                                <li key={platform}>
                                    <strong>{platform}:</strong>
                                    <input value={url} onChange={(e) => setClientData({...clientData, social_links: {...clientData.social_links, [platform]:e.target.value}})}/>
                                    <button onClick={() => removeSocialLink(platform)}>Remove</button>
                                    <br/>
                                </li>
                            ))}
                            <li>
                                <strong>Add new link:</strong>
                                <input placeholder="Platform" onChange={(e) => setNewPlatform(e.target.value)} />
                                <input placeholder="URL" onChange={(e) => setNewUrl(e.target.value)} />
                                <button onClick={() => addSocialLink(newPlatform, newUrl)}>Add</button>
                                <br/>
                            </li>
                        </ul>
                    </div>
                }
                Public name: <input type="checkbox" checked={clientData.prenume_public} onChange={(e) => setClientData({...clientData, prenume_public: e.target.checked})} /><br/>
                Public last name: <input type="checkbox" checked={clientData.nume_public} onChange={(e) => setClientData({...clientData, nume_public: e.target.checked})} /><br/>
                Public social links: <input type="checkbox" checked={clientData.social_public} onChange={(e) => setClientData({...clientData, social_public: e.target.checked})} /><br/>
                {error && <p style={{ color: 'red' }}>{error}</p>}
                <button onClick={saveChanges}>Save changes</button>
            </div>
        </div>
    );
}

export default UpdateClientData;