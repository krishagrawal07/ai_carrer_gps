import asyncio
import os
import sys

# Add backend directory to sys.path so we can import from app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend")))

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import AsyncSessionLocal, engine, Base
from app.models.career import Career
from app.models.skill import Skill
from app.models.certification import Certification

async def init_db():
    async with engine.begin() as conn:
        # Create all tables (useful for local dev without migrations)
        await conn.run_sync(Base.metadata.create_all)

async def seed_data():
    async with AsyncSessionLocal() as session:
        # Check if we already have data
        from sqlalchemy import select
        result = await session.execute(select(Career).limit(1))
        if result.scalar_one_or_none():
            print("Database already seeded!")
            return

        print("Seeding skills...")
        skills = [
            Skill(name="Python", category="Programming", difficulty_level="beginner"),
            Skill(name="SQL", category="Database", difficulty_level="beginner"),
            Skill(name="Machine Learning", category="Data Science", difficulty_level="advanced"),
            Skill(name="Deep Learning", category="Data Science", difficulty_level="advanced"),
            Skill(name="React", category="Frontend", difficulty_level="intermediate"),
        ]
        session.add_all(skills)
        await session.commit()
        
        print("Seeding careers...")
        careers = [
            Career(
                title="Data Scientist",
                slug="data-scientist",
                description="Analyzes and interprets complex data to help organizations make better decisions.",
                category="Data",
                avg_salary_min=800000,
                avg_salary_max=2500000,
                demand_level="Very High"
            ),
            Career(
                title="Machine Learning Engineer",
                slug="ml-engineer",
                description="Designs and builds machine learning systems and AI models.",
                category="Engineering",
                avg_salary_min=1000000,
                avg_salary_max=3000000,
                demand_level="Very High"
            )
        ]
        session.add_all(careers)
        await session.commit()
        
        print("Database seeding completed successfully!")

if __name__ == "__main__":
    asyncio.run(init_db())
    asyncio.run(seed_data())
