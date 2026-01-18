import { useState } from "react";
import { updateClientData } from "../api/clients";


const ClientInfo = ({ client }) => {
    const [editMode, setEditMode] = useState(false);
    const [clientData, setClientData] = useState({ ...client });
    const [newPlatform, setNewPlatform] = useState('');
    const [newUrl, setNewUrl] = useState('');

    const addSocialLink = (platform, url) => {
        setClientData({
            ...clientData,
            social_links: {
                ...clientData.social_links,
                [platform]: url
            }
        })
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
            window.location.reload();
        } catch (error) {
            console.error('Error updating client data:', error.message);
        }

        setEditMode(false);
    }

    if (editMode) {
        return (
            <div style={{ border: '1px solid black', margin: '10px', padding: '10px' }}>
                <p><strong>Client ID:</strong> {clientData._id}</p>
                <strong>Name:</strong> <input value={clientData.nume} onChange={(e) => setClientData({...clientData, nume: e.target.value})} /><br/>
                <strong>Last Name:</strong> <input value={clientData.prenume} onChange={(e) => setClientData({...clientData, prenume: e.target.value})} /><br/>
                <strong>Email:</strong> <input value={clientData.email} onChange={(e) => setClientData({...clientData, email: e.target.value})} /><br/>
                <h4>Social Links:</h4>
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
                
                Public name: <input type="checkbox" checked={clientData.prenume_public} onChange={(e) => setClientData({...clientData, prenume_public: e.target.checked})} /><br/>
                Public last name: <input type="checkbox" checked={clientData.nume_public} onChange={(e) => setClientData({...clientData, nume_public: e.target.checked})} /><br/>
                Public social links: <input type="checkbox" checked={clientData.social_public} onChange={(e) => setClientData({...clientData, social_public: e.target.checked})} /><br/>
                <button onClick={saveChanges}>Save changes</button>
                <button onClick={() => setEditMode(false)}>Cancel</button>
            </div>
        )
    }
    else {
        return (
            <div style={{ border: '1px solid black', margin: '10px', padding: '10px' }}>
                <p><strong>Client ID:</strong> {client._id}</p>
                <p><strong>Name:</strong> {client.nume}</p>
                <p><strong>Last Name:</strong> {client.prenume}</p>
                <p><strong>Email:</strong> {client.email}</p>
                <h4>Social Links:</h4>
                {client.social_links && Object.keys(client.social_links).length > 0 ? (
                    <ul>
                        {Object.entries(client.social_links).map(([platform, url]) => (
                            <li key={platform}>
                                <strong>{platform}:</strong> <a href={url} target="_blank" rel="noopener noreferrer">{url}</a>
                            </li>
                        ))}
                    </ul>
                ) : (
                    <p>No social links available.</p>
                )}
                <p><strong>Public name:</strong> {client.prenume_public ? "Yes" : "No"}</p>
                <p><strong>Public last name:</strong> {client.nume_public ? "Yes" : "No"}</p>
                <p><strong>Public social links:</strong> {client.social_public ? "Yes" : "No"}</p>
                <button onClick={() => setEditMode(true)}>Edit</button>
            </div>
        )
    }
}

export default ClientInfo;