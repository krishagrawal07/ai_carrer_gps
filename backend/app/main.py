"""
AI Career GPS — FastAPI Application Entry Point
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

from app.config import settings
from app.db.database import engine, Base
from app.routers import (
    auth,
    profile,
    career,
    skills,
    roadmap,
    resume,
    readiness,
    projects,
    certifications,
    resources,
    chat,
    health,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    # Startup: create tables if they don't exist (dev only)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ AI Career GPS Backend started")
    yield
    # Shutdown
    await engine.dispose()
    print("🛑 AI Career GPS Backend stopped")


app = FastAPI(
    title="AI Career GPS API",
    description="Intelligent Career Guidance Platform — REST API",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── Middleware ──────────────────────────────────────────────
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ────────────────────────────────────────────────
app.include_router(health.router, tags=["Health"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(profile.router, prefix="/api/v1/profile", tags=["Profile"])
app.include_router(career.router, prefix="/api/v1/career", tags=["Career Matching"])
app.include_router(skills.router, prefix="/api/v1/skills", tags=["Skill Analysis"])
app.include_router(roadmap.router, prefix="/api/v1/roadmap", tags=["Learning Roadmap"])
app.include_router(resume.router, prefix="/api/v1/resume", tags=["Resume Analyzer"])
app.include_router(readiness.router, prefix="/api/v1/readiness", tags=["Job Readiness"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["Projects"])
app.include_router(
    certifications.router, prefix="/api/v1/certifications", tags=["Certifications"]
)
app.include_router(resources.router, prefix="/api/v1/resources", tags=["Resources"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["AI Career Coach"])
