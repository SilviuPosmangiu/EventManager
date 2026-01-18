import { apiEvents } from "./axios";

// Evenimente

export const getAllEvents = async (location, searchName, type) => {
    try {
        let url = '/events';
        if (location || searchName || type) {
            const params = new URLSearchParams();
            if (location) params.append('location', location);
            if (searchName) params.append('name', searchName);
            if (type) params.append('type', type);
            url += `?${params.toString()}`;
        }
        const response = await apiEvents.get(url);
        return response.data;
    } catch (error) {
        throw error;
    }
}

export const getPacketsByEvent = async (event_id) => {
    try {
        const response = await apiEvents.get(`/events/${event_id}/event-packets`);
        return response.data;
    } catch (error) {
        throw error;
    }
}


// Pachete
export const getAllPackages = async (page, itemsPerPage, availableTickets) => {
    try {
        let url = '/event-packets';
        if ((page && itemsPerPage) || availableTickets) {
            const params = new URLSearchParams();
            if (page && itemsPerPage) {
                params.append('page', page);
                params.append('items_per_page', itemsPerPage);
            }
            if (availableTickets) {
                params.append('available_tickets', availableTickets);
            }
            url += `?${params.toString()}`;
        }
        const response = await apiEvents.get(url);
        return response.data;
    } catch (error) {
        throw error;
    }
}


export const getEventsByPacket = async (packet_id) => {
    try {
        const response = await apiEvents.get(`/event-packets/${packet_id}/events`);
        return response.data;
    } catch (error) {
        throw error;
    }
}