# AI Career GPS - Complete Project Structure

## Project Overview
AI Career GPS is a production-ready, intelligent career guidance platform leveraging AI/ML to help students identify suitable career paths, assess job readiness, and generate personalized learning roadmaps.

## Directory Structure

```
AI-Career-GPS/
├── frontend/                          # Next.js React Application
│   ├── src/
│   │   ├── app/                      # Next.js App Router
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx
│   │   │   ├── dashboard/
│   │   │   ├── profile/
│   │   │   ├── career-analysis/
│   │   │   ├── roadmap/
│   │   │   ├── resume-analyzer/
│   │   │   ├── chat/
│   │   │   └── api/                 # API routes
│   │   ├── components/
│   │   │   ├── ui/                  # Shadcn UI components
│   │   │   ├── layout/
│   │   │   ├── forms/
│   │   │   ├── career/
│   │   │   └── dashboard/
│   │   ├── hooks/                   # React hooks
│   │   ├── services/                # API client services
│   │   ├── types/                   # TypeScript types
│   │   ├── utils/                   # Utility functions
│   │   ├── styles/                  # Global styles
│   │   └── lib/                     # Library utilities
│   ├── public/                      # Static assets
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.js
│   ├── tailwind.config.ts
│   ├── postcss.config.js
│   └── .eslintrc.json
│
├── backend/                          # FastAPI Python Application
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                  # FastAPI app entry point
│   │   ├── config.py                # Configuration management
│   │   ├── dependencies.py          # Dependency injection
│   │   ├── middleware/              # Custom middleware
│   │   ├── routers/
│   │   │   ├── auth.py              # Authentication endpoints
│   │   │   ├── users.py             # User management
│   │   │   ├── career.py            # Career analysis endpoints
│   │   │   ├── skills.py            # Skill gap analysis
│   │   │   ├── roadmap.py           # Learning roadmap generation
│   │   │   ├── resume.py            # Resume analysis
│   │   │   ├── chat.py              # AI career coach chatbot
│   │   │   └── health.py            # Health check endpoint
│   │   ├── models/                  # SQLAlchemy models
│   │   │   ├── user.py
│   │   │   ├── career.py
│   │   │   ├── skill.py
│   │   │   ├── roadmap.py
│   │   │   └── resume.py
│   │   ├── schemas/                 # Pydantic schemas
│   │   │   ├── user.py
│   │   │   ├── career.py
│   │   │   └── roadmap.py
│   │   ├── services/                # Business logic
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   ├── career_service.py
│   │   │   ├── skill_service.py
│   │   │   ├── roadmap_service.py
│   │   │   ├── resume_service.py
│   │   │   └── chat_service.py
│   │   ├── utils/                   # Utilities
│   │   │   ├── validators.py
│   │   │   ├── jwt_handler.py
│   │   │   └── errors.py
│   │   └── db/
│   │       ├── database.py
│   │       ├── session.py
│   │       └── migrations/          # Alembic migrations
│   │
│   ├── tests/
│   │   ├── test_auth.py
│   │   ├── test_career.py
│   │   └── conftest.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── Dockerfile
│   └── pyproject.toml
│
├── ml/                               # Machine Learning Pipeline
│   ├── models/
│   │   ├── career_recommender.py    # Career classification model
│   │   ├── skill_matcher.py         # Skill similarity engine
│   │   ├── readiness_predictor.py   # Job readiness regression
│   │   └── resume_analyzer.py       # Resume NLP analysis
│   ├── training/
│   │   ├── train_career_model.py
│   │   ├── train_readiness_model.py
│   │   └── data_preprocessing.py
│   ├── embeddings/
│   │   ├── skill_embeddings.py
│   │   └── career_embeddings.py
│   ├── data/
│   │   ├── raw/
│   │   ├── processed/
│   │   └── datasets.py
│   ├── evaluation/
│   │   ├── metrics.py
│   │   └── validation.py
│   ├── inference/
│   │   ├── career_inference.py
│   │   ├── skill_inference.py
│   │   └── readiness_inference.py
│   ├── requirements.txt
│   ├── config.yaml
│   └── notebooks/
│       ├── exploratory_analysis.ipynb
│       └── model_training.ipynb
│
├── database/                        # Database Setup
│   ├── schema.sql                   # Complete schema definition
│   ├── migrations/
│   │   └── versions/
│   ├── seed_data.sql               # Initial data
│   └── indexes.sql                 # Database indexes
│
├── docs/                            # Documentation
│   ├── ARCHITECTURE.md              # System architecture
│   ├── API_DESIGN.md                # API specifications
│   ├── DATABASE_SCHEMA.md           # Database documentation
│   ├── ML_PIPELINE.md               # ML pipeline details
│   ├── DEPLOYMENT.md                # Deployment guide
│   ├── SETUP.md                     # Local setup guide
│   ├── CONTRIBUTING.md              # Contributing guidelines
│   ├── API_ENDPOINTS.md             # Complete endpoint list
│   └── diagrams/
│       ├── system_architecture.png
│       ├── data_flow.png
│       └── er_diagram.png
│
├── docker/
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   ├── Dockerfile.ml
│   └── docker-compose.yml
│
├── config/
│   ├── nginx.conf                   # Nginx configuration
│   ├── .env.example                 # Environment variables template
│   └── supervisord.conf             # Process management
│
├── scripts/
│   ├── setup_dev.sh                # Development setup
│   ├── setup_db.sh                 # Database initialization
│   ├── train_models.sh             # ML model training
│   ├── migrate_db.sh               # Database migration
│   └── deploy.sh                   # Deployment script
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                  # CI/CD pipeline
│   │   ├── tests.yml               # Test automation
│   │   └── deploy.yml              # Deployment automation
│   └── copilot-instructions.md
│
├── .gitignore
├── README.md                        # Project README
├── ARCHITECTURE.md                  # System architecture document
├── PROJECT_ROADMAP.md              # Development roadmap
├── FEATURES.md                     # Feature list
├── API_DESIGN.md                   # Complete API design
├── DATABASE_SCHEMA.md              # Database design
├── ML_COMPONENTS.md                # ML pipeline documentation
├── DEPLOYMENT.md                   # Deployment guide
├── PITCH.md                        # Startup/Hackathon pitch
├── package.json                     # Root package.json
├── docker-compose.yml               # Production docker-compose
└── .env.example                     # Environment variables template
```

## Technology Stack

### Frontend
- **Framework**: Next.js 14+ with App Router
- **UI Library**: React 18+
- **Styling**: Tailwind CSS 3+
- **Component Library**: Shadcn UI
- **State Management**: React Context API + Zustand
- **API Client**: Axios with interceptors
- **Form Handling**: React Hook Form + Zod
- **Charts**: Recharts
- **PDF Handling**: PDF.js and react-pdf
- **Testing**: Jest + React Testing Library

### Backend
- **Framework**: FastAPI
- **Server**: Uvicorn
- **ORM**: SQLAlchemy 2.0
- **Database**: PostgreSQL 14+
- **Vector DB**: pgvector
- **Authentication**: JWT (PyJWT)
- **Validation**: Pydantic
- **Async Tasks**: Celery + Redis
- **Email**: Sendgrid/SMTP
- **File Storage**: AWS S3 / MinIO
- **Testing**: Pytest + pytest-asyncio
- **API Documentation**: Swagger/OpenAPI

### Machine Learning
- **ML Framework**: Scikit-Learn, XGBoost
- **Deep Learning**: PyTorch / TensorFlow (for embeddings)
- **NLP**: Transformers (BERT), Sentence Transformers
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **Model Serving**: FastAPI + joblib
- **Experiment Tracking**: MLflow
- **Feature Store**: Feast (optional)

### Database
- **Primary DB**: PostgreSQL 14+
- **Vector DB**: pgvector
- **Cache**: Redis
- **Search**: Elasticsearch (optional)

### DevOps & Deployment
- **Containerization**: Docker + Docker Compose
- **Frontend Hosting**: Vercel / Netlify
- **Backend Hosting**: Railway / Heroku / AWS EC2
- **Database Hosting**: Railway / AWS RDS / Supabase
- **CI/CD**: GitHub Actions
- **Monitoring**: Sentry + Prometheus + Grafana
- **Logging**: ELK Stack / CloudWatch

## Key Features

1. **User Profile Analysis** - Comprehensive skill and interest profiling
2. **AI Career Matching** - ML-powered career recommendations
3. **Skill Gap Analysis** - Identify missing skills with priority scoring
4. **Personalized Roadmaps** - AI-generated learning paths (30/90 days, 6m, 1yr)
5. **Job Readiness Score** - ML-based readiness assessment (0-100)
6. **Resume Analyzer** - NLP-based resume evaluation and improvement
7. **Project Recommender** - Skill-aligned project suggestions
8. **Certification Guide** - Ranked certification recommendations
9. **Resource Hub** - Curated learning materials
10. **AI Career Coach** - RAG-powered conversational AI

## Development Phases

### Phase 1: Foundation (Weeks 1-4)
- Project setup and configuration
- Database design and implementation
- User authentication system
- Basic UI framework

### Phase 2: Core Features (Weeks 5-12)
- User profile management
- Career matching algorithm
- Skill gap analysis
- Basic roadmap generation

### Phase 3: Advanced Features (Weeks 13-20)
- Resume analyzer with NLP
- AI Career Coach chatbot
- Job readiness scoring
- Certification recommendations

### Phase 4: Polish & Deployment (Weeks 21-24)
- Testing and QA
- Performance optimization
- Deployment and monitoring
- Documentation completion

## Deployment Strategy

- **Frontend**: Vercel (automatic deployments from main branch)
- **Backend**: Railway or AWS ECS with auto-scaling
- **Database**: Railway PostgreSQL or AWS RDS
- **Redis**: Heroku or AWS ElastiCache
- **ML Models**: Packaged with backend, served via API
- **Monitoring**: Sentry for errors, Prometheus for metrics

## Getting Started

See individual setup guides in `docs/` folder:
- `SETUP.md` - Local development setup
- `DEPLOYMENT.md` - Production deployment
- `API_DESIGN.md` - API endpoints and usage
