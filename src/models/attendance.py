"""
Attendance Data Model

SQLAlchemy model for attendance records following TRD database schema.
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class AttendanceRecord(Base):
    """
    Attendance Record Model
    
    Represents biometric attendance data with PostgreSQL schema compliance.
    """
    __tablename__ = 'attendance_records'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    employee_id = Column(String(50), ForeignKey('employees.employee_id'), nullable=False)
    device_id = Column(String(50), ForeignKey('devices.device_id'), nullable=False)
    punch_time = Column(DateTime, nullable=False)
    punch_type = Column(String(10), nullable=False)  # IN, OUT, BREAK
    biometric_type = Column(String(20), nullable=False)  # FINGER, FACE, IRIS
    template_quality = Column(Integer)
    device_timestamp = Column(DateTime)
    created_timestamp = Column(DateTime, default=datetime.utcnow)
    modified_timestamp = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    sync_status = Column(String(20), default='PENDING')
    sync_timestamp = Column(DateTime)
    sync_error = Column(String)
    hrms_id = Column(String(50))
    checksum = Column(String(64))
    
    # Relationships
    employee = relationship("Employee", back_populates="attendance_records")
    device = relationship("Device", back_populates="attendance_records")
    
    def __repr__(self):
        return f"<AttendanceRecord(id={self.id}, employee_id='{self.employee_id}', punch_time='{self.punch_time}')>"