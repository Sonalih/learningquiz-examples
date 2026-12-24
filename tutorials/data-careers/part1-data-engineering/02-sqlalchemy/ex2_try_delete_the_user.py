# Data Careers with Python, lesson 2: Databases and SQL from Python with SQLAlchemy
# Example 2, try this change: Delete the user.
# Learn it step by step on https://learningquiz.in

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

    user = session.query(User).filter_by(name="Charlie").first()
    session.delete(user)                   # marks the row for deletion
    session.commit()                       # the DELETE happens here
    print(session.query(User).count())
