# Data Careers with Python, lesson 2: Databases and SQL from Python with SQLAlchemy
# Example 2, original version.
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
    session.commit()                       # pushes the INSERT to the database

    user = session.query(User).filter_by(name="Charlie").first()
    print(user.id, user.name, user.email)

    user.email = "charlie.new@example.com"  # just change the attribute
    session.commit()                        # the UPDATE happens here
    print(user.email)
