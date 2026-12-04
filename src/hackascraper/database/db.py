from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

engine = create_engine("sqlite:///hackascraper.db", echo=False)

class Base(DeclarativeBase):
    pass

def init_db():
    import models
    Base.metadata.create_all(engine)