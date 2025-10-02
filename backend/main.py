from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.login_routes import router as login_router

app = FastAPI(title="Login Demo API")

# CORS
origins = ["http://localhost:3000", "http://localhost:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(login_router, prefix="/api")
