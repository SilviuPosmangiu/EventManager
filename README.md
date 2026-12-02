# EventManager

An event management and ticketing platform built as a set of microservices. Event owners publish **events** and **event packages**, clients buy **tickets** and manage their profile, and administrators oversee client data. Each service has its own database, and every request is authorized through a central gRPC identity service.

> University project for the *Programarea Orientată pe Servicii (POS)* course, 2025–2026. The full specification is in [`Docs/ProiectPOS.pdf`](Docs/ProiectPOS.pdf).

---

## Architecture

```
                         ┌──────────────────────────┐
                         │  event_platform (React)  │
                         │     localhost:5173       │
                         └────────────┬─────────────┘
                 HTTPS + access_token cookie (JWT)
        ┌─────────────────────┼──────────────────────┐
        ▼                     ▼                      ▼
┌───────────────┐   ┌──────────────────┐   ┌──────────────────┐
│auth_gateway_api│   │   events_api     │◄─►│   clients_api    │
│  REST :8445   │   │ REST+HATEOAS:8443│   │ REST+HATEOAS:8444│
└───────┬───────┘   └───┬─────────┬────┘   └───┬─────────┬────┘
        │ gRPC          │ gRPC    │            │ gRPC    │
        ▼               ▼         ▼            ▼         ▼
┌───────────────────────────┐  ┌──────────┐        ┌──────────┐
│     auth_api (gRPC)       │  │db_events │        │db_clients│
│         :50051            │  │ MariaDB  │        │ MongoDB  │
└─────────────┬─────────────┘  └──────────┘        └──────────┘
              ▼
        ┌──────────┐
        │ db_users │
        │ MariaDB  │
        └──────────┘
```

| Service | Description | Stack | Database | Host port |
|---|---|---|---|---|
| `auth_api` | Identity service: login, registration, JWT issuing, validation and revocation | Python, gRPC | MariaDB `Utilizatori` (`db_users`) | `50051` |
| `auth_gateway_api` | REST facade over `auth_api` for the browser; stores the JWT in an HttpOnly cookie | FastAPI, Hypercorn | – | `8445` (HTTPS) |
| `events_api` | CRUD for events, event packages and tickets, with HATEOAS links | FastAPI, SQLAlchemy | MariaDB `Date` (`db_events`) | `8443` (HTTPS) |
| `clients_api` | CRUD for client profiles and the tickets they own, with HATEOAS links | FastAPI, Beanie / Motor | MongoDB `Clienti` (`db_clients`) | `8444` (HTTPS) |
| `event_platform` | Web UI | React 19, Vite, React Router, Axios | – | `5173` |

Database ports are also exposed for debugging: `db_events` → `3307`, `db_users` → `3308`, `db_clients` → `27018`.

### Authentication flow
1. The UI sends credentials to `auth_gateway_api` (`POST /login`).
2. The gateway calls `IDMService.Authenticate` on `auth_api` over gRPC and receives a signed JWT.
3. The JWT is set as an `access_token` HttpOnly cookie (valid for 1 hour).
4. `events_api` and `clients_api` read the cookie and call `IDMService.ValidateToken` on each protected request to get the user's id and role.
5. `POST /logout` calls `RevokeToken`, so the token stops being accepted.

`clients_api` also signs in to `auth_api` with a dedicated **service** account so it can call `events_api` on its own behalf (for example, when buying a ticket).

### Roles
| Role | Permissions |
|---|---|
| `admin` | List and view all client profiles |
| `event-owner` | Create, update and delete **their own** events and packages; view the tickets sold for them |
| `client` | Manage their own profile, buy tickets, view their tickets |
| `service` | Internal service-to-service calls |
| *guest* (not logged in) | Browse events and packages |

---

## API overview

Interactive Swagger docs for every REST service are at `https://localhost:<port>/docs`.

### Auth Gateway: `https://localhost:8445/api/auth-gateway`
| Method | Path | Description |
|---|---|---|
| POST | `/login` | Authenticate and set the `access_token` cookie |
| POST | `/register` | Create a new user account |
| POST | `/logout` | Revoke the token and clear the cookie |
| GET | `/validate-token` | Return the current user's id, role and email |

### Events API: `https://localhost:8443/api/event-manager`
| Method | Path | Description |
|---|---|---|
| GET, POST | `/events` | List events (filter by `name`, `location`, `type`) / create an event |
| GET, PUT, DELETE | `/events/{event_id}` | Read / update / delete an event |
| GET | `/events/{id}/event-packets` | Packages that include an event |
| GET | `/events/{id}/tickets` | Tickets sold for an event |
| GET, POST | `/event-packets` | List / create packages |
| GET, PUT, DELETE | `/event-packets/{packet_id}` | Read / update / delete a package |
| GET, POST | `/event-packets/{id}/events` | List / add events in a package |
| DELETE | `/event-packets/{id_p}/events/{id_e}` | Remove an event from a package |
| GET | `/event-packets/{id}/tickets` | Tickets sold for a package |
| GET, PUT | `/tickets/{cod}` | Read a ticket / create a ticket with a given code (service account only) |

### Clients API: `https://localhost:8444/api/clients-manager`
| Method | Path | Description |
|---|---|---|
| GET, POST | `/clients` | List clients (admin) / create a client profile |
| GET, PUT | `/clients/{client_id}` | Read / update a client profile |
| GET, POST | `/clients/{client_id}/tickets` | List / buy tickets for a client |

### gRPC: `IDMService` (`auth_api/proto/idm_service.proto`)
```proto
rpc Authenticate(AuthRequest)   returns (AuthResponse);
rpc Register(RegisterRequest)   returns (AuthResponse);
rpc ValidateToken(TokenRequest) returns (TokenValidationResponse);
rpc RevokeToken(TokenRequest)   returns (TokenRevokeResponse);
```

---

## Getting started

### Prerequisites
- Docker and Docker Compose
- Node.js 20+ and npm (for the frontend)
- OpenSSL (to generate the development TLS certificate)

### 1. Generate TLS certificates
The REST services are served over HTTPS by Hypercorn and expect `certs/cert.pem` and `certs/key.pem`. The `certs/` folder is git-ignored, so create it yourself:

```bash
mkdir -p certs
openssl req -x509 -newkey rsa:4096 -nodes -days 365 \
  -keyout certs/key.pem -out certs/cert.pem \
  -subj "/CN=localhost"
```

Because the certificate is self-signed, open `https://localhost:8443/docs`, `https://localhost:8444/docs` and `https://localhost:8445/docs` once in your browser and accept the warning. Otherwise the frontend's requests will be blocked.

### 2. Start the backend
```bash
./restart.sh        # docker-compose down && docker-compose up --build -d
```
On first startup the databases are created and seeded from the scripts in `docker/*/db_*`.

### 3. Start the frontend
```bash
cd event_platform
npm install
npm run dev         # http://localhost:5173
```

### Test accounts
The seed data creates these users (for **development only**):

| Email | Password | Role |
|---|---|---|
| `admin@grpc.com` | `admin` | admin |
| `event_owner@grpc.com` | `event_owner` | event-owner |
| `client@grpc.com` | `client` | client |
| `service@grpc.com` | `service` | service |

---

## Configuration

Every setting in `docker-compose.yaml` has a development default and can be overridden through a `.env` file in the repository root (git-ignored). The main variables are:

| Variable | Used by | Purpose |
|---|---|---|
| `SECRETKEY` | `auth_api` | JWT signing key: **change it outside development** |
| `DATABASEURL_EVENTS` / `DATABASEURL_CLIENTS` / `DATABASEURL_AUTH` | APIs | Database connection strings |
| `AUTH_SERVICE_URL` | REST APIs | gRPC address of `auth_api` (default `auth_api:50051`) |
| `EVENTS_API_URL` / `CLIENTS_API_URL` | REST APIs | URLs for service-to-service calls |
| `SERVICE_USERNAME` / `SERVICE_PASSWORD` | `clients_api` | Credentials of the internal service account |
| `MYSQL_*`, `MONGO_INITDB_*` | databases | Root/app credentials and database names |
| `DEBUG` | all | Enables debug mode (default `True`) |

The source folders are mounted into the containers and Hypercorn runs with `--reload`, so backend code changes take effect without rebuilding.

---

## Testing

A small gRPC client script checks `auth_api` directly:

```bash
pip install -r requirements.txt
python -m tests.grpc.test_grpc --host localhost --port 50051 \
  --username client@grpc.com --password client
```

---

## Project structure

```
.
├── auth_api/            # gRPC identity service (server.py, proto/, generated/, db/)
├── auth_gateway_api/    # REST → gRPC gateway for the browser
├── events_api/          # Events / packages / tickets REST API (SQL)
│   ├── api/routers/     #   evenimente.py, pachete.py, bilete.py
│   ├── crud/            #   create / read / update / delete
│   ├── models/          #   SQLAlchemy models
│   ├── schemas/         #   Pydantic schemas
│   └── external/        #   DB session, gRPC client, HATEOAS helpers
├── clients_api/         # Clients REST API (MongoDB), same layout as events_api
├── event_platform/      # React frontend (src/pages, src/components, src/api)
├── docker/              # Dockerfiles and database init scripts per service
├── db_scripts/          # Standalone SQL scripts for the users database
├── tests/grpc/          # gRPC test client
├── Docs/                # Project specification (PDF)
├── docker-compose.yaml
├── requirements.txt     # Python dependencies shared by all backend services
└── restart.sh           # Rebuild and restart all containers
```

---

Maintained by **Silviu Posmangiu**.
