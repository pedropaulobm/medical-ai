"""
Data models for structured medical information.
"""
from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Vitals:
    """Patient vital signs."""
    blood_pressure: Optional[str] = None
    heart_rate: Optional[str] = None
    temperature: Optional[str] = None
    respiratory_rate: Optional[str] = None
    oxygen_saturation: Optional[str] = None
    weight: Optional[str] = None
    height: Optional[str] = None


@dataclass
class MedicalNote:
    """Structured medical note representation."""
    patient_name: Optional[str] = None
    patient_id: Optional[str] = None
    date_of_visit: Optional[str] = None
    chief_complaint: Optional[str] = None
    history_of_present_illness: Optional[str] = None
    past_medical_history: Optional[List[str]] = None
    medications: Optional[List[str]] = None
    allergies: Optional[List[str]] = None
    vitals: Optional[Vitals] = None
    physical_examination: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None
    follow_up: Optional[str] = None
    additional_notes: Optional[str] = None

    def __post_init__(self):
        """Initialize default values for list fields."""
        if self.past_medical_history is None:
            self.past_medical_history = []
        if self.medications is None:
            self.medications = []
        if self.allergies is None:
            self.allergies = []
        if self.vitals is None:
            self.vitals = Vitals()
