# System Architecture - AI Career GPS

## 📐 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                             │
│  ┌──────────────────────┐              ┌──────────────────────┐ │
│  │   Web Application    │              │   Mobile App (Future)│ │
│  │   (Next.js + React)  │              │   (React Native)     │ │
│  └──────────────────────┘              └──────────────────────┘ │
└────────────────────────────┬───────────────────────────────────┘
                             │
                    ┌────────▼────────┐
                    │  API Gateway    │
                    │ (Rate Limiting, │
                    │  Auth, Routing) │
                    └────────┬────────┘
                             │
┌────────────────────────────▼───────────────────────────────────┐
│                      APPLICATION LAYER                         │
│                      (FastAPI Backend)                         │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │               REST API Endpoints                         │ │
│  │ ┌──────────────┐ ┌──────────────┐ ┌──────────────────┐  │ │
│  │ │User Profile  │ │Career Match  │ │Skill Analysis   │  │ │
│  │ │Endpoints     │ │Endpoints     │ │Endpoints        │  │ │
│  │ └──────────────┘ └──────────────┘ └──────────────────┘  │ │
│  │ ┌──────────────┐ ┌──────────────┐ ┌──────────────────┐  │ │
│  │ │Roadmap Gen   │ │Resume        │ │Project Recom.   │  │ │
│  │ │Endpoints     │ │Analyzer      │ │Endpoints        │  │ │
│  │ └──────────────┘ └──────────────┘ └──────────────────┘  │ │
│  └──────────────────────────────────────────────────────────┘ │
│                             │                                  │
│  ┌──────────────────────────▼──────────────────────────────┐ │
│  │           SERVICE LAYER (Business Logic)                │ │
│  │  ┌──────────────────────────────────────────────────┐  │ │
│  │  │ UserProfileService │ CareerMatchService         │  │ │
│  │  │ SkillGapService    │ RoadmapService             │  │ │
│  │  │ ResumeAnalyzerService │ JobReadinessService     │  │ │
│  │  │ ProjectRecommendService │ CertificationService  │  │ │
│  │  └──────────────────────────────────────────────────┘  │ │
│  └──────────────────────────────────────────────────────────┘ │
│                             │                                  │
│  ┌──────────────────────────▼──────────────────────────────┐ │
│  │             ML/AI LAYER                                 │ │
│  │  ┌─────────────────────────────────────────────────┐  │ │
│  │  │ Career Recommendation Model (XGBoost/RF)       │  │ │
│  │  │ Skill Similarity Engine (Sentence Transformers)│  │ │
│  │  │ Job Readiness Predictor (Regression)           │  │ │
│  │  │ Resume Analyzer (BERT + NLP)                   │  │ │
│  │  │ Career Clustering (K-Means)                    │  │ │
│  │  │ RAG Pipeline (LLM + Embeddings)                │  │ │
│  │  └─────────────────────────────────────────────────┘  │ │
│  └──────────────────────────────────────────────────────────┘ │
└────────────────────────────┬───────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
    ┌────────┐          ┌─────────┐         ┌──────────┐
    │ Auth   │          │ Database│         │Vector DB │
    │ Service│          │PostgreSQL         │(pgvector)│
    └────────┘          └─────────┘         └──────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
    ┌─────────────┐   ┌──────────────┐   ┌──────────────┐
    │   OpenAI    │   │  LangChain   │   │  External    │
    │   API       │   │  (RAG)       │   │  APIs        │
    └─────────────┘   └──────────────┘   └──────────────┘
```

---

## 🔄 System Components

### 1. **Frontend Layer**
- **Next.js Application** - Server-side rendering, API routes, static generation
- **React Components** - Reusable UI components using Shadcn UI
- **State Management** - React Context + TanStack Query
- **Forms** - React Hook Form with Zod validation
- **Visualization** - Recharts for analytics dashboards

### 2. **API Gateway**
- **Authentication** - JWT + OAuth2.0
- **Rate Limiting** - 100 req/min per user
- **CORS** - Cross-origin resource sharing
- **Request Validation** - Schema validation
- **Response Compression** - Gzip compression

### 3. **Application Layer** (FastAPI)
- **RESTful Endpoints** - Stateless, cacheable
- **WebSocket Support** - Real-time chatbot
- **Background Tasks** - Celery for async processing
- **Caching** - Redis cache layer

### 4. **Service Layer**
- **UserProfileService** - Profile CRUD and analysis
- **CareerMatchService** - Career recommendation logic
- **SkillGapService** - Skill comparison and gap identification
- **RoadmapService** - Learning path generation
- **ResumeAnalyzerService** - PDF parsing and analysis
- **JobReadinessService** - Readiness scoring
- **ProjectRecommendationService** - Project suggestions
- **CertificationService** - Certification ranking
- **ChatService** - RAG-based chatbot
- **ResourceService** - Learning resource curation

### 5. **ML/AI Layer**
**Models:**
- Career Recommendation (XGBoost/Random Forest)
- Skill Similarity Engine (Sentence Transformers)
- Job Readiness Predictor (Linear/Ridge Regression)
- Resume Analyzer (BERT)
- Career Clustering (K-Means)

**Frameworks:**
- scikit-learn, XGBoost, Pandas, NumPy
- Sentence-Transformers, spaCy, BERT
- LangChain, OpenAI API

### 6. **Data Layer**
- **PostgreSQL** - Relational data (users, profiles, careers, skills)
- **pgvector** - Vector embeddings storage
- **Redis** - Caching and session management
- **S3** - Resume PDFs and media files

### 7. **External Integrations**
- **OpenAI API** - GPT-4 for career coach chatbot
- **LangChain** - RAG pipeline orchestration
- **PDF Libraries** - PDF.js, pdfplumber
- **Third-party APIs** - Coursera, Udemy, LinkedIn (future)

---

## 📊 Data Flow

### Career Recommendation Flow
```
User Input
    ↓
[Profile Creation Service]
    ↓
[Data Preprocessing & Feature Engineering]
    ↓
[Career Recommendation Model]
    ↓
[Ranking & Scoring]
    ↓
[Output: Career Matches with %]
```

### Skill Gap Analysis Flow
```
User Skills + Career Choice
    ↓
[Skill Extraction & Normalization]
    ↓
[Embedding Generation (Sentence Transformers)]
    ↓
[Skill Similarity Calculation (Cosine Distance)]
    ↓
[Gap Identification]
    ↓
[Priority & Difficulty Scoring]
    ↓
[Output: Missing Skills with Details]
```

### Resume Analysis Flow
```
PDF Upload
    ↓
[PDF Parsing & Text Extraction]
    ↓
[NLP Processing (spaCy/BERT)]
    ↓
[Keyword Extraction]
    ↓
[ATS Score Calculation]
    ↓
[Skill Detection & Validation]
    ↓
[Output: Analysis Report]
```

### Learning Roadmap Generation Flow
```
Career Choice + Current Skills
    ↓
[Skill Gap Analysis]
    ↓
[Resource Database Query]
    ↓
[Learning Path Generation (Graph Algorithm)]
    ↓
[Timeline Calculation]
    ↓
[Resource Curation (Courses, Projects, Certifications)]
    ↓
[Output: Personalized Roadmap]
```

### AI Career Coach Flow
```
User Query
    ↓
[Query Embedding]
    ↓
[Vector Database Similarity Search]
    ↓
[Document Retrieval (RAG)]
    ↓
[LLM Prompt Construction]
    ↓
[OpenAI API Call]
    ↓
[Response Generation & Streaming]
    ↓
[Output: Career Advice]
```

---

## 🔌 API Categories

### User Management APIs
- POST /api/auth/register
- POST /api/auth/login
- POST /api/auth/logout
- GET /api/auth/profile
- PUT /api/auth/profile
- DELETE /api/auth/account

### Profile Management APIs
- POST /api/profile/create
- GET /api/profile/{user_id}
- PUT /api/profile/{user_id}
- POST /api/profile/skills/add
- DELETE /api/profile/skills/{skill_id}

### Career Recommendation APIs
- POST /api/career/analyze
- GET /api/career/matches
- GET /api/career/{career_id}/details
- GET /api/career/demand-trends

### Skill Analysis APIs
- POST /api/skills/gap-analysis
- GET /api/skills/learning-resources
- POST /api/skills/validate

### Learning Roadmap APIs
- POST /api/roadmap/generate
- GET /api/roadmap/{user_id}
- PUT /api/roadmap/{roadmap_id}
- GET /api/roadmap/progress

### Resume Analysis APIs
- POST /api/resume/upload
- GET /api/resume/analysis
- POST /api/resume/improve-suggestions

### Job Readiness APIs
- POST /api/readiness/score
- GET /api/readiness/assessment
- GET /api/readiness/benchmarks

### Certification APIs
- GET /api/certifications/recommended
- GET /api/certifications/by-career
- POST /api/certifications/track

### Project Recommendation APIs
- POST /api/projects/recommend
- GET /api/projects/{project_id}
- POST /api/projects/track

### Chatbot APIs
- POST /api/chat/message
- GET /api/chat/history
- DELETE /api/chat/history

---

## 🛡️ Security Architecture

### Authentication
- **JWT Tokens** - 15-minute access, 7-day refresh tokens
- **OAuth2.0** - Google, GitHub integration
- **Password Hashing** - bcrypt with salt rounds 10

### Authorization
- **RBAC** - Student, Admin, Career Counselor roles
- **Resource-level Access** - Users only access own data
- **API Scoping** - Token-based endpoint permissions

### Data Protection
- **Encryption** - TLS 1.3 for transport
- **Database** - Encrypted at rest (AWS RDS)
- **Sensitive Fields** - AES-256 encryption for SSN, emails
- **API Keys** - Stored in secure vaults (HashiCorp Vault)

### Privacy
- **GDPR Compliance** - Data deletion, consent management
- **Audit Logging** - All API calls logged
- **Rate Limiting** - DDoS protection
- **Input Validation** - SQL injection, XSS prevention

---

## 📈 Scalability Design

### Horizontal Scaling
- **Stateless APIs** - Easy replica scaling
- **Load Balancing** - Nginx round-robin
- **Database Replication** - PostgreSQL master-slave
- **Vector DB Clustering** - Distributed embeddings

### Caching Strategy
- **Redis Cache** - User profiles (24h TTL)
- **API Response Caching** - GET requests (1h TTL)
- **ML Model Caching** - Career matches (weekly refresh)
- **CDN Caching** - Static assets (Cloudflare)

### Database Optimization
- **Indexing** - On frequently queried columns
- **Partitioning** - Large tables by user_id
- **Query Optimization** - Query analyzer reports
- **Connection Pooling** - PgBouncer (100 connections)

### Async Processing
- **Task Queue** - Celery + Redis
- **Background Jobs** - Resume analysis, email notifications
- **Batch Processing** - Weekly model retraining
- **WebSocket** - Real-time chatbot responses

---

## 🚀 Deployment Architecture

### Local Development
```
docker-compose up -d
├── PostgreSQL (localhost:5432)
├── Redis (localhost:6379)
├── Backend API (localhost:8000)
└── Frontend (localhost:3000)
```

### Production Deployment
```
                    ┌─────────────────────┐
                    │   Vercel (Frontend) │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │  Cloudflare CDN     │
                    │  (Static Assets)    │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │  API Gateway        │
                    │  (Railway/AWS ALB)  │
                    └──────────┬──────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
   ┌─────────┐            ┌──────────┐        ┌────────────┐
   │Backend  │            │Database  │        │Vector DB   │
   │FastAPI  │            │AWS RDS   │        │Pinecone    │
   │(Railway)│            │PostgreSQL│        │(or pgvector│
   └─────────┘            └──────────┘        │hosted)     │
                                              └────────────┘
```

---

## 📊 Performance Targets

- **API Response Time** - <500ms (p95)
- **ML Model Inference** - <2s for career matching
- **Resume Analysis** - <30s for PDF processing
- **Chatbot Response** - <5s for AI response
- **Database Query** - <100ms (p95)
- **Frontend Load Time** - <2s (Largest Contentful Paint)
- **Uptime SLA** - 99.9%

---

## 🔄 Integration Points

### Third-party Services
1. **OpenAI** - GPT-4 API for chatbot
2. **LangChain** - RAG pipeline orchestration
3. **Auth0** (optional) - Advanced authentication
4. **SendGrid** - Email notifications
5. **AWS S3** - File storage
6. **Stripe** (future) - Premium subscriptions

### Data Sources
1. Career database (custom built)
2. Skill taxonomy (custom built)
3. Certification catalog (manual + API sync)
4. Project repository (GitHub, Kaggle)
5. Learning resources (YouTube, Coursera metadata)

---

## 🎯 Monitoring & Observability

### Logging
- **Backend Logs** - Structured JSON logging (Python logging)
- **Frontend Logs** - Client-side error tracking (Sentry)
- **Database Logs** - Query performance monitoring

### Metrics
- **Application Metrics** - Response times, error rates (Prometheus)
- **Infrastructure Metrics** - CPU, memory, disk (Grafana)
- **Business Metrics** - Users, conversions, career matches

### Alerting
- **Uptime Monitoring** - UptimeRobot
- **Error Rate Alerts** - >5% triggers notification
- **Performance Alerts** - API latency >1s
- **Database Alerts** - Connection pool exhaustion

---

## 📝 Architecture Decisions (ADR)

### ADR-001: Use PostgreSQL with pgvector
**Decision:** PostgreSQL for relational data + pgvector for embeddings  
**Rationale:** Single source of truth, reduced complexity, cost-effective  
**Alternatives Considered:** MongoDB + Pinecone (higher cost)

### ADR-002: FastAPI for Backend
**Decision:** FastAPI with async/await  
**Rationale:** High performance, type safety, automatic API docs  
**Alternatives Considered:** Django (slower), Node.js (less ML integration)

### ADR-003: Next.js for Frontend
**Decision:** Next.js with App Router  
**Rationale:** SSR for SEO, built-in API routes, excellent DX  
**Alternatives Considered:** React SPA (slower initial load)

### ADR-004: OpenAI API for LLM
**Decision:** OpenAI GPT-4 + LangChain  
**Rationale:** Best quality, mature ecosystem, manageable costs  
**Alternatives Considered:** Local models (higher latency, lower quality)

---

This architecture is designed to be:
- ✅ **Scalable** - Horizontal scaling for high load
- ✅ **Reliable** - Multiple redundancy layers
- ✅ **Maintainable** - Clear separation of concerns
- ✅ **Secure** - Multiple security layers
- ✅ **Observable** - Comprehensive monitoring
