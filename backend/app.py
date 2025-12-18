"""
Backend service (FastAPI) - starter

Purpose:
- Expose a POST /compute endpoint that accepts JSON payload {"a": <num>, "b": <num>}
- Perform a computation (e.g., division) and return the result
- Log normal and error events
- On specific error conditions (e.g., division by zero), call notify.send_email(...)
  NOTE: notify.send_email is a skeleton and should read SMTP creds from env variables.

TODOs for students:
- Validate input using Pydantic models (or manual checks)
- Implement computation and return JSON response
- Add logging for success and failure cases
- Call notify.send_email(subject, body) when a critical error occurs
- Keep credentials out of code and use environment variables
"""
from notify import send_email

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging

# Basic logger
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

app = FastAPI(title="Lab2 Backend - Compute Service")


class ComputeRequest(BaseModel):
    a: float
    b: float


class ComputeResponse(BaseModel):
    result: float


@app.post("/compute", response_model=ComputeResponse)
def compute(req: ComputeRequest):
    try:
        logging.info(f"Received compute request: a={req.a}, b={req.b}")

        if req.b == 0:
            logging.error("Division by zero attempted in backend")

            try:
                send_email(
                    "Lab 2 Backend Error",
                    "Division by zero occurred in compute endpoint"
                )
            except Exception as e:
                logging.exception("Email sending failed")

            raise HTTPException(status_code=400, detail="b must not be zero")

        result = req.a / req.b
        logging.info(f"Computation successful: result={result}")
        return ComputeResponse(result=result)

    except HTTPException:
        raise
    except Exception:
        logging.exception("Unhandled exception in /compute")
        raise HTTPException(status_code=500, detail="Internal server error")



@app.get("/health")
def health():
    """Simple health endpoint"""
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
