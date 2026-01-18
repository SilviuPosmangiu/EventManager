import { getAllEvents } from "../api/events";
import EventInfo from "../components/EventInfo";
import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";
import { useNavigate } from "react-router-dom";


const Events = () => {
    const [allEvents, setAllEvents] = useState([]);
    const [location, setLocation] = useState(null);
    const [type, setType] = useState(null);
    const [searchName, setSearchName] = useState(null);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchEvents = async () => {
            try {
                const results = await getAllEvents(location, searchName, type);
                setAllEvents(results.evenimente);
                console.log('Events:', results);
            } catch (error) {
                console.error('Error fetching events:', error.message);
            }
        };

        fetchEvents();
    }, [location, type, searchName]);
    
    return (
        <div>
            <h1>Events Page</h1>
            <div>
                <h4>Filter Events</h4>
                Location: <input
                    type="text"
                    placeholder="Search by location"
                    value={location || ''}
                    onChange={(e) => setLocation(e.target.value)}
                /><br/>
                Name: <input
                    type="text"
                    placeholder="Search by name"
                    value={searchName || ''}
                    onChange={(e) => setSearchName(e.target.value)}
                /><br/>
                Type: <input
                    type="text"
                    placeholder="Search by type"
                    value={type || ''}
                    onChange={(e) => setType(e.target.value)}
                /><br/>
            </div><br/>

            <ul>
                <li>
                    <strong>New Event: </strong><button onClick={() => navigate('/create-update-event')}>Add</button>
                </li>
                {allEvents.map((event) => (
                    <li key={event.eveniment.ID}>
                        <EventInfo event={event.eveniment} />
                    </li>
                ))}
            </ul>
        </div>
    )
}

export default Events;