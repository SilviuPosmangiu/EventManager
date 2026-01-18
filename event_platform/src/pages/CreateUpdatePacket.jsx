import { Navigate, useParams } from "react-router-dom";
import { getEventById } from "../api/events";
import { useEffect, useState } from "react";
import { verifyToken } from "../api/auth";
import { useNavigate } from "react-router-dom";
import { createPacket, updatePacket } from "../api/events";


const CreateUpdatePacket = () => {
    const { packetId } = useParams();
    const [packetData, setPacketData] = useState(null);
    const [user, setUser] = useState(null);
    const [error, setError] = useState(null);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchEventData = async () => {
            const userData = await verifyToken();
            setUser(userData);
            if (userData.role !== 'event-owner') {
                console.error('Access denied. Only event owners can create or update packets.');
                navigate('/');
                return;
            }
            if (packetId) {
                try {
                    const data = await getPacketById(packetId);
                    setPacketData(data.pachet);
                } catch (error) {
                    console.error('Error fetching packet data:', error.message);
                    setError('Error fetching packet data: ' + error.response.data.detail || error.message);
                }
            }
            else {
                const newPacketData = {
                    nume: '',
                    locatie: '',
                    tip: '',
                    descriere: '',
                    numarLocuri: 0,
                    ID_OWNER: userData.sub
                };
                setPacketData(newPacketData);
            }
        };

        fetchEventData();
    }, []);

    const savePacket = async () => {
        if (packetId) {
            // Update existing packet
            try {
                const response = await updatePacket(packetId, packetData);
                console.log('Packet updated successfully:', response);
                alert('Packet updated successfully!');
            } catch (error) {
                console.error('Error updating packet:', error.message);
                setError('Error updating packet: ' + error.message);
            }
        } else {
            // Create new packet
            try {
                const response = await createPacket(packetData);
                console.log('Packet created successfully:', response);
                setPacketData(response.pachet);
                navigate('/create-update-packet/' + response.pachet.ID);
                alert('Packet created successfully!');
            } catch (error) {
                console.error('Error creating packet:', error.message);
                setError('Error creating packet: ' + error.message);
            }
        }
    };

    return (
        <div>
            {packetId ? (<h1>Update Packet Page</h1>) : (<h1>Create Packet Page</h1>)}
            {error && <div style={{ color: 'red' }}>Error: {error}</div>}
            {packetData && (
                <div>
                    <label>
                        Name:
                        <input
                            type="text"
                            value={packetData.nume}
                            onChange={(e) => setPacketData({ ...packetData, nume: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Location:
                        <input
                            type="text"
                            value={packetData.locatie}
                            onChange={(e) => setPacketData({ ...packetData, locatie: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Type:
                        <input
                            type="text"
                            value={packetData.tip}
                            onChange={(e) => setPacketData({ ...packetData, tip: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Description:
                        <textarea
                            value={packetData.descriere}
                            onChange={(e) => setPacketData({ ...packetData, descriere: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Capacity:
                        <input
                            type="number"
                            value={packetData.numarLocuri}
                            onChange={(e) => setPacketData({ ...packetData, numarLocuri: parseInt(e.target.value, 10) })}
                        />
                    </label>
                    <br />
                    <button onClick={savePacket}>{packetId ? 'Update Packet' : 'Create Packet'}</button>
                </div>
            )}
        </div>
    );
};

export default CreateUpdatePacket;