# Vapi Voice Appointment Agent

> An AI voice agent for healthcare appointment scheduling. Patients book, check and cancel appointments through natural phone-style conversations, powered by **Vapi AI**, **FastAPI** and **SQLAlchemy**.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---
![Project Image](VoiceAgent.jpeg)

## Overview

Booking a doctor's appointment usually means hold music, front-desk calls and manual calendar checks. This project replaces that flow with a voice assistant that understands the patient's request, calls backend tools in real time and confirms the result out loud.

Vapi AI handles speech-to-text, the LLM conversation and text-to-speech. This FastAPI service is the tool backend: Vapi calls its webhooks whenever the assistant needs to read or change appointment data.

---

## Key Features

- **Natural voice interaction**: human-like conversations with LLM tool calling through Vapi AI.
- **Appointment scheduling**: books consultations with patient name, reason for visit and exact time slot.
- **Availability checking**: lists active appointments for any date so the agent can suggest free slots.
- **Appointment cancellation**: finds an existing booking and marks it as canceled on request.
- **Strict validation**: Pydantic v2 schemas validate every request and response.
- **Streamlit test portal**: a dashboard to simulate and verify agent actions without making a call.
- **Webhook ready**: works with ngrok so Vapi can reach your local server during development.

---

## Architecture

```mermaid
flowchart LR
    P[Patient] -- voice --> V[Vapi AI Assistant]
    V -- tool call (HTTPS webhook) --> N[ngrok tunnel]
    N --> F[FastAPI backend]
    F --> D[(SQLite via SQLAlchemy)]
    F -- JSON result --> V
    V -- spoken reply --> P
    S[Streamlit portal] -- REST --> F
```

**Request flow**

1. The patient speaks to the Vapi assistant.
2. The LLM decides which tool to use (schedule, list or cancel).
3. Vapi sends an HTTPS request to the matching FastAPI endpoint.
4. FastAPI validates the payload, runs the database operation and returns JSON.
5. The assistant turns the result into a spoken response.

---

## Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python 3.11+** | Core language |
| **FastAPI** | Async REST API framework |
| **Vapi AI** | Voice orchestration and LLM tool calling |
| **SQLAlchemy 2.0** | ORM for modeling and querying data |
| **Pydantic v2** | Request/response validation |
| **SQLite** | Lightweight relational database |
| **Streamlit** | Interactive testing dashboard |
| **Uvicorn** | ASGI server |
| **uv** | Fast Python package and environment manager |
| **ngrok** | Public tunnel for local webhooks |

---

## Project Structure

```text
vapi-voice-appointment-agent/
├── backend.py            # FastAPI endpoints, Pydantic schemas, business logic
├── database.py           # SQLAlchemy engine, session handling, Appointment model
├── dummy_frontend.py     # Streamlit portal for manual testing
├── appointments.db       # SQLite database (auto-generated on first run)
├── pyproject.toml        # Dependencies and project metadata
├── uv.lock               # Locked dependency versions
└── README.md             # Project documentation
```

---

## Getting Started

### Prerequisites

- Python 3.11 or newer
- [uv](https://github.com/astral-sh/uv) (recommended) or pip
- [ngrok](https://ngrok.com/) account and CLI
- A [Vapi](https://vapi.ai) account

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/vapi-voice-appointment-agent.git
cd vapi-voice-appointment-agent

# Install dependencies
uv sync
```

### Run the backend

```bash
uv run backend.py
```

- API base URL: `http://127.0.0.1:4444`
- Swagger docs: `http://127.0.0.1:4444/docs`

The SQLite database and tables are created automatically on first run.

### Run the test portal (optional)

In a second terminal:

```bash
uv run streamlit run dummy_frontend.py
```

Open `http://localhost:8501` to simulate scheduling, listing and cancellation.

---

## Vapi AI Integration

### 1. Expose your server

```bash
ngrok http 4444
```

Copy the HTTPS forwarding URL, for example `https://your-domain.ngrok-free.app`.

### 2. Create the custom tools in the Vapi dashboard

| Tool | Method | URL |
| :--- | :--- | :--- |
| Schedule Appointment | `POST` | `https://your-domain.ngrok-free.app/schedule_appointment` |
| List Appointments | `POST` | `https://your-domain.ngrok-free.app/list_appointments` |
| Cancel Appointment | `POST` | `https://your-domain.ngrok-free.app/cancel_appointment` |

### 3. Attach the tools to your assistant

Add all three tools to your assistant and describe in its system prompt when each one should be used (for example: "Always check availability before booking").

---

## API Reference

### `POST /schedule_appointment`

Creates a new appointment.

```json
{
  "patient_name": "John Doe",
  "reason": "Routine Checkup",
  "start_time": "2026-11-03T10:00:00Z"
}
```

### `POST /list_appointments`

Returns all active (non-canceled) appointments for a date.

| Parameter | Type | Description |
| :--- | :--- | :--- |
| `date` | query, `YYYY-MM-DD` | The day to check |

### `POST /cancel_appointment`

Cancels a patient's appointment on a given date.

```json
{
  "patient_name": "John Doe",
  "data": "2026-11-03T00:00:00Z"
}
```

> Interactive request/response schemas are always available at `/docs`.

---

## Roadmap

- [ ] Doctor and department-based availability rules
- [ ] Prevent double-booking of the same slot
- [ ] Appointment rescheduling tool
- [ ] PostgreSQL support for production deployments
- [ ] Webhook authentication and request signing
- [ ] SMS / email confirmations
- [ ] Docker setup and cloud deployment

---

## Contributing

Contributions are welcome. Fork the repo, create a feature branch and open a pull request with a clear description of your change.

---

## License

Released under the [MIT License](LICENSE).

---

## Author

**Inam Ur Rehman**, AI/ML Developer
GitHub: [@Muinam](https://github.com/Muinam)
