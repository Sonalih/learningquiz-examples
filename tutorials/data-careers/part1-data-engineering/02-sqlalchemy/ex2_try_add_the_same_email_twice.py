# Data Careers with Python, lesson 2: Databases and SQL from Python with SQLAlchemy
# Example 2, try this change: Add the same email twice.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

engine = create_engine("sqlite:///:memory:")

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(100), unique=True)

Base.metadata.create_all(engine)           # builds the table from the class

with Session(engine) as session:
    session.add(User(name="Charlie", email="charlie@example.com"))
    session.commit()

    session.add(User(name="Chuck", email="charlie@example.com"))   # same email again
    session.commit()
