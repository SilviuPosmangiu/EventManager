import { apiClients } from "./axios";

export const getClientData = async () => {
    try {
        const response = await apiClients.get('/clients');
        return response.data;
    }
    catch (error) {
        throw error;
    }
}

export const createClient = async (clientData) => {
    try {
        const response = await apiClients.post('/clients', clientData);
        return response;
    }
    catch (error) {
        throw error;
    }
}

export const updateClientData = async (client_id, clientData) => {
    try {
        const response = await apiClients.put(`/clients/${client_id}`, clientData);
        return response.data;
    }
    catch (error) {
        throw error;
    }
}

export const getTicketsByClient = async (client_id) => {
    try {
        const response = await apiClients.get(`/clients/${client_id}/tickets`);
        return response.data;
    }
    catch (error) {
        throw error;
    }
}

export const addTicketToClient = async (client_id, ticketData) => {
    try {
        const response = await apiClients.post(`/clients/${client_id}/tickets`, ticketData);
        return response.data;
    }
    catch (error) {
        throw error;
    }
}