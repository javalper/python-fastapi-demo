# Python FastAPI Demo

A Python FastAPI project with a compound interest calculator web application.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/javalper/python-fastapi-demo.git
cd python-fastapi-demo
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

### Local Development

Run the application using uvicorn:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Running on Remote Server

1. SSH into your remote server
2. Follow the installation steps above
3. Run the application:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

For production deployment, consider using a process manager like systemd or supervisor to keep the application running.

## Features

### Compound Interest Calculator

A web-based calculator that computes compound interest based on:
- Principal amount
- Annual interest rate
- Time period (years, months, days)

Access the calculator at: `http://localhost:8000/calculator`

## API Endpoints

### GET /

Returns a simple JSON message.

**Response:**
```json
{
  "message": "Hello, World!"
}
```

### GET /calculator

Returns the compound interest calculator web page.

### POST /calculate-compound-interest

Calculates compound interest based on the provided parameters.

**Request Body:**
```json
{
  "principal": 10000,
  "annual_rate": 15,
  "years": 2,
  "months": 6,
  "days": 0
}
```

**Response:**
```json
{
  "principal": 10000,
  "annual_rate": 15,
  "time_period": {
    "years": 2,
    "months": 6,
    "days": 0,
    "total_years": 2.5
  },
  "final_amount": 14182.23,
  "interest_earned": 4182.23
}
```

## Testing the API

You can test the endpoints using curl:
```bash
curl http://localhost:8000/
curl -X POST http://localhost:8000/calculate-compound-interest \
  -H "Content-Type: application/json" \
  -d '{"principal": 10000, "annual_rate": 15, "years": 2, "months": 6, "days": 0}'
```

Or visit:
- `http://localhost:8000/calculator` for the web calculator
- `http://localhost:8000/docs` for the interactive API documentation (Swagger UI)

## Production Considerations

For production deployment on a remote server:

1. Use a production ASGI server like Gunicorn with Uvicorn workers:
```bash
pip install gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

2. Set up a reverse proxy (nginx or Apache) to handle SSL/TLS and forward requests to the FastAPI application

3. Configure firewall rules to allow traffic on the appropriate port

4. Use a process manager (systemd, supervisor) to ensure the application starts on boot and restarts on failure
