import { apiAuthGateway } from "./axios";

export const login = async (email, password) => {
    try {
        const response = await apiAuthGateway.post('/login', {
            email,
            password
        });
        return response.data;
    } catch (error) {
        throw error;
    }
};

export const logout = async () => {
    try {
        const response = await apiAuthGateway.post('/logout');
        return response.data;
    } catch (error) {
        throw error;
    }
}

export const verifyToken = async () => {
    try {
        const response = await apiAuthGateway.get('/validate-token');
        return response.data;
    } catch (error) {
        throw error;
    }
}

export const register = async (email, password) => {
    try {
        const response = await apiAuthGateway.post('/register', {
            email,
            password
        });
        return response.data;
    } catch (error) {
        throw error;
    }
}