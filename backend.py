# Step 1: Import Database object
from sqlalchemy import select
from fastapi import Depends
from sqlalchemy.orm import Session
from dbm import dumb
from database import init_db, Appointment, get_db

init_db()

# Step 3: Create Data contracts using pydantic models

from pydantic import BaseModel
from typing import Optional
import datetime as dt

class AppointmentCreate(BaseModel):
    patient_name: str
    reason: str
    start_time: dt.datetime    

class AppointmentResponse(BaseModel):
    id: int
    patient_name: str
    reason: str | None
    start_time: dt.datetime
    canceled: bool
    created_at: dt.datetime

class CancelAppointmentCreate(BaseModel):
    patient_name: str
    data: dt.datetime

class CancelAppointmentResponse(BaseModel):
    cancel_count: int


# Step 2: Create Fastapi application and endlpoint pseudo code
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Schedule appointment endpoint
@app.post("/schedule_appointment")
async def schedule_appointment(request: AppointmentCreate, db: Session= Depends(get_db)):
    try:
        new_appointment = Appointment(
            patient_name = request.patient_name,
            reason = request.reason,
            start_time = request.start_time
        )
        db.add(new_appointment)
        db.commit()
        db.refresh(new_appointment)

        new_appointment_obj = AppointmentResponse(
            id = new_appointment.id,
            patient_name = new_appointment.patient_name,
            reason = new_appointment.reason,
            start_time = new_appointment.start_time,
            canceled = new_appointment.canceled,
            created_at = new_appointment.created_at
        )
        return new_appointment_obj

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Cancel appointment endpoint
@app.post("/cancel_appointment")
async def cancel_appointment(request: CancelAppointmentCreate, db: Session= Depends(get_db)):
    start_dt = dt.datetime.combine(request.data, dt.time.min)
    end_dt = start_dt + dt.timedelta(days=1)
    
    result = db.execute(
        select(Appointment).where(Appointment.patient_name == request.patient_name)
        .where(Appointment.start_time >= start_dt)
        .where(Appointment.start_time < end_dt)
        .where(Appointment.canceled == False)
    )
    appointment = result.scalars().all()
    
    if not appointment:
        raise HTTPException(status_code=404, detail="No appointment found")
    
    for appt in appointment:
        appt.canceled = True
    
    db.commit()
    
    return CancelAppointmentResponse(cancel_count=len(appointment))

# List appointments endpoint
@app.post("/list_appointments")
async def list_appointments(date: dt.date, db: Session= Depends(get_db)):
    start_dt = dt.datetime.combine(date, dt.time.min)
    end_dt = start_dt + dt.timedelta(days=1)
    
    result = db.execute(
        select(Appointment)
        .where(Appointment.canceled == False)
        .where(Appointment.start_time >= start_dt)
        .where(Appointment.start_time < end_dt)
        .order_by(Appointment.start_time.asc())
    )
    booked_appointments = []
    for appointment in result.scalars().all():
        appointment_obj = AppointmentResponse(
            id = appointment.id,
            patient_name = appointment.patient_name,
            reason = appointment.reason,
            start_time = appointment.start_time,
            canceled = appointment.canceled,
            created_at = appointment.created_at
        )
        booked_appointments.append(appointment_obj)
    
    return booked_appointments


# Step 4: Write actual code
import uvicorn
if __name__ == "__main__":
    uvicorn.run("backend:app", host="127.0.0.1", port=4444, reload=True)

# Step 5: Streamlit dashboard (Just for testing)
