from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from api import routes, middleware
from storage.database import init_db
import uvicorn

app = FastAPI(title="VSMK API Abuse Shield", version="1.0.0")

# Mount Static Files
app.mount("/static", StaticFiles(directory="dashboard/static"), name="static")
templates = Jinja2Templates(directory="dashboard/templates")

# Middleware
app.middleware("http")(middleware.log_requests_middleware)

# Routes
app.include_router(routes.router)

@app.on_event("startup")
def on_startup():
    init_db()
    print("""
    =========================================
       VSMK API ABUSE SHIELD - ONLINE
       Intent-Aware Detection System
    =========================================
    """)

@app.get("/dashboard")
def dashboard_view(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

if __name__ == "__main__":
    uvicorn.run("api.main:app", host="0.0.0.0", port=8000, reload=True)
