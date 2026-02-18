# CyclopsVision POC v3

Backend service for the Vocational AI Instructor, designed to analyze video demonstrations and generate step-by-step lesson plans.

## Prerequisites

- Python 3.8 or higher
- `pip` (Python package installer)

## Installation

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repository_url>
    cd cyclopsvision_POC_v3
    ```

2.  **Create a virtual environment**:
    ```bash
    python3 -m venv venv
    ```

3.  **Activate the virtual environment**:
    - On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```
    - On Windows:
        ```bash
        .\venv\Scripts\activate
        ```

4.  **Install dependencies**:
    ```bash
    pip install -r backend/requirements.txt
    ```

5.  **Environment Configuration**:
    - Create a `.env` file in the `backend/` directory if it doesn't exist.
    - Add your OpenAI API key:
        ```env
        OPENAI_API_KEY=your_openai_api_key_here
        ```

## Running the Application

To start the backend server, run:

```bash
uvicorn backend.main:app --reload
```

The server will start at `http://127.0.0.1:8000`.

## API Documentation

Once the server is running, you can access the interactive API docs at:
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Testing

To check if the setup is correct, you can run the basic test script (make sure venv is active):

```bash
python test_api.py
```
