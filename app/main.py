from fastapi import FastAPI
from app.database import engine, Base
from app.routers import operator, lead, bot, stats

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mini CRM",
    description="Mini CRM",
    version="1.0.0"
)

app.include_router(operator.router)
app.include_router(lead.router)
app.include_router(bot.router)
app.include_router(stats.router)

