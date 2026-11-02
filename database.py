from sqlalchemy import create_engine, Boolean, Column, Integer, String, DateTime
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base
import datetime

DATABASE_URL = "sqlite:///./appointments.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

base = declarative_base()

class Appointment(base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True, index=True) # Database mein Index ek technique hai jo data ko quickly search aur retrieve karne mein help karti hai.
    patient_name = Column(String, index=True)
    reason = Column(String, nullable=True)
    start_time = Column(String, index=True)
    canceled = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.now)



def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    base.metadata.create_all(bind=engine)
    print("Database aur tables kamyabi se create ho gayi hain!")


if __name__ == "__main__":
    init_db()
