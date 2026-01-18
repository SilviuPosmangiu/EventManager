import axios from 'axios';

export const apiAuthGateway = axios.create({
  baseURL: 'https://localhost:8445/api/auth-gateway',
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiEvents = axios.create({
    baseURL: 'https://localhost:8443/api/event-manager',
    withCredentials: true,
    headers: {
      'Content-Type': 'application/json',
    },
})

export const apiClients = axios.create({
    baseURL: 'https://localhost:8444/api/clients-manager',
    withCredentials: true,
    headers: {
      'Content-Type': 'application/json',
    },
})