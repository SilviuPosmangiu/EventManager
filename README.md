# EventManager

EventManager is an **Event Management Platform** built with a **microservices architecture**:
- **Two REST APIs (HATEOAS-enabled)** for CRUD operations
- **One gRPC service** for authentication & validation (application security)
- A **React** web interface
- **Docker Compose** for local orchestration

---

## Architecture Overview

### Services
1) **Events & Tickets Service (REST + HATEOAS)**
- CRUD for **events** and **tickets**
- Database: **SQL**

2) **Clients Service (REST + HATEOAS)**
- CRUD for **client/customer data**
- Database: **MongoDB**

3) **Auth Service (gRPC)**
- Authentication + validation (securing the application)
- Database: **SQL** (users + passwords)

### Frontend
- **React** web application that consumes the REST APIs (and uses auth/validation via the backend flow)

---

## Tech Stack
- **Frontend:** React
- **Backend:** REST (HATEOAS), gRPC
- **Databases:** SQL (events/tickets + auth), MongoDB (clients)
- **Containerization/Orchestration:** Docker + Docker Compose

---

## Getting Started (Docker)

### Prerequisites
- Docker
- Docker Compose

### Run everything
From the repository root:
```bash
./start.sh
```

---

## Configuration
The project is designed to run via Docker Compose. Service configuration (ports, database credentials, connection strings) is typically defined in:
- `docker-compose.yml`

---

## Services & APIs

### REST APIs (HATEOAS)
Both REST services expose **HATEOAS links** in responses to guide navigation through resources.

- **Events & Tickets REST API**
  - CRUD for events/tickets (SQL-backed)

- **Clients REST API**
  - CRUD for client/customer data (MongoDB-backed)

### gRPC Authentication Service
The gRPC service handles:
- authentication
- validation / authorization checks used to secure the application
- user credentials stored in an SQL database

---

## Project Structure (typical)
Your repository likely includes folders similar to:
- `event_platform/` – React UI
- `events_api/` – REST (HATEOAS) + SQL
- `clients_api/` – REST (HATEOAS) + MongoDB
- `auth_api/` – gRPC + SQL
- `docker-compose.yml` – orchestration

---
Maintained by **Silviu Posmangiu**
