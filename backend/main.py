from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Hello World API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/hello")
def hello(name: str = None):
    greeting = f"Hello, {name}!" if name else "Hello, World!"
    return {
        "message": greeting,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }


@app.get("/api/time")
def get_time():
    now = datetime.now(timezone.utc)
    return {
        "time": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "formatted": (
            f"{now.strftime('%B')} {now.day}, {now.year} "
            f"{now.hour % 12 or 12}:{now.strftime('%M')} "
            f"{'AM' if now.hour < 12 else 'PM'} UTC"
        ),
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}
