import { Navigate, useParams } from "react-router-dom";
import { getEventById } from "../api/events";
import { useEffect, useState } from "react";
import { verifyToken } from "../api/auth";
import { useNavigate } from "react-router-dom";
import { createEvent, updateEvent } from "../api/events";


const CreateUpdateEvent = () => {
    const { eventId } = useParams();
    const [eventData, setEventData] = useState(null);
    const [user, setUser] = useState(null);
    const [error, setError] = useState(null);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchEventData = async () => {
            const userData = await verifyToken();
            setUser(userData);
            if (userData.role !== 'event-owner') {
                console.error('Access denied. Only event owners can create or update events.');
                navigate('/');
                return;
            }
            if (eventId) {
                try {
                    const data = await getEventById(eventId);
                    setEventData(data.eveniment);
                } catch (error) {
                    console.error('Error fetching event data:', error.message);
                    setError('Error fetching event data: ' + error.response.data.detail || error.message);
                }
            }
            else {
                const newEventData = {
                    nume: '',
                    locatie: '',
                    tip: '',
                    descriere: '',
                    numarLocuri: 0,
                    ID_OWNER: userData.sub
                };
                setEventData(newEventData);
            }
        };

        fetchEventData();
    }, []);

    const saveEvent = async () => {
        if (eventId) {
            // Update existing event
            try {
                const response = await updateEvent(eventId, eventData);
                console.log('Event updated successfully:', response);
                alert('Event updated successfully!');
            } catch (error) {
                console.error('Error updating event:', error.message);
                setError('Error updating event: ' + error.message);
            }
        } else {
            // Create new event
            try {
                const response = await createEvent(eventData);
                console.log('Event created successfully:', response);
                setEventData(response.eveniment);
                navigate('/create-update-event/' + response.eveniment.ID);
                alert('Event created successfully!');
            } catch (error) {
                console.error('Error creating event:', error.message);
                setError('Error creating event: ' + error.message);
            }
        }
    };

    return (
        <div>
            {eventId ? (<h1>Update Event Page</h1>) : (<h1>Create Event Page</h1>)}
            {error && <div style={{ color: 'red' }}>Error: {error}</div>}
            {eventData && (
                <div>
                    <label>
                        Name:
                        <input
                            type="text"
                            value={eventData.nume}
                            onChange={(e) => setEventData({ ...eventData, nume: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Location:
                        <input
                            type="text"
                            value={eventData.locatie}
                            onChange={(e) => setEventData({ ...eventData, locatie: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Type:
                        <input
                            type="text"
                            value={eventData.tip}
                            onChange={(e) => setEventData({ ...eventData, tip: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Description:
                        <textarea
                            value={eventData.descriere}
                            onChange={(e) => setEventData({ ...eventData, descriere: e.target.value })}
                        />
                    </label>
                    <br />
                    <label>
                        Capacity:
                        <input
                            type="number"
                            value={eventData.numarLocuri}
                            onChange={(e) => setEventData({ ...eventData, numarLocuri: parseInt(e.target.value, 10) })}
                        />
                    </label>
                    <br />
                    <button onClick={saveEvent}>{eventId ? 'Update Event' : 'Create Event'}</button>
                </div>
            )}
        </div>
    );
};

export default CreateUpdateEvent;