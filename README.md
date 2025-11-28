# Message-persistence-service

A Python backend microservice for storing and retrieving chat messages for an AI assistant chatbot.

## Endpoints
| Method | Endpoint | Description | Status Code |
| :--- | :--- | :--- | :--- |
| GET | /messages/ | List Messages. Supports pagination via ?skip= and ?limit=. | 200 OK |
| POST | /messages/ | Create Message. Returns the created message object. | 201 Created |
| GET | /messages/{id} | Get Detail. Retrieve a specific message by its UUID. | 200 OK |
| PUT | /messages/{id} | Update Message. Modify an existing message. | 200 OK |
| DELETE | /messages/{id} | Delete Message. Permanently remove a message. | 204 No Content |

## Structure

```
Message-persistence-service
│
├── app/
│    ├─ models/                 # Database tables and ORM definitions
│    │   └─ message.py          
│    ├─ routers/                # API path operations/endpoints
│    │   └─ message.py
│    ├─ schemas/                # Pydantic models for request/response validation
│    │   ├─ __init__.py
│    │   ├─ base.py
│    │   ├─ requests.py
│    │   └─ responses.py
│    ├─ service/                # Model CRUD operations
│    │   └─ message.py
│    ├─ __init.py__
│    ├─ config.py
│    ├─ database.py              # Database connection and session handling
│    ├─ security.py              # Authentication logic
│    └─ main.py                  # Application entry point
├── tests/
│    ├─ __init__.py
│    ├─ conftest.py             # Shared configuration
│    ├─ test_api.py             # Tests HTTP requests
│    └─ test_schemas.py         # Tests field validation
├── requirements.txt  
├── docker-compose.yml 
├── Dockerfile            
├── .env.example     
├── .gitignore                 
└── README.md          
```

## Run the app
- Build docker image
`docker compose build --no-cache `

- Run tests 
`docker compose run --rm tests`

- Run docker image
`docker run --rm -p 8000:8000 --env DATABASE_URL="sqlite+aiosqlite:///app.db" message-persistence-service-web:latest`

- Check running app on: http://localhost:8000/docs