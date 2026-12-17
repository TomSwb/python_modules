#!/usr/bin/env python3

from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validation(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError("Telepathic contact requires at "
                             "least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals (> 7.0) should include "
                             "received messages")
        return self


def bon_example() -> None:
    print("========================================")
    try:
        contact1 = AlienContact.model_validate({
            "contact_id": "AC_2024_001",
            "timestamp": "2026-12-17T14:36:00",
            "location": "Area 51, Nevada",
            "contact_type": "radio",
            "signal_strength": 8.5,
            "duration_minutes": 45,
            "witness_count": 5,
            "message_received": "Greetings from Zeta Reticuli",
            "is_verified": True
        })
        print("Valid contact report:")
        print(f"ID: {contact1.contact_id}")
        print(f"Type: {contact1.contact_type}")
        print(f"Location: {contact1.location}")
        print(f"Signal: {contact1.signal_strength}/10")
        print(f"Duration: {contact1.duration_minutes} minutes")
        print(f"Witnesses: {contact1.witness_count}")
        if contact1.message_received:
            print(f"Message: {contact1.message_received!r}")
    except ValidationError as e:
        err = e.errors()[0]
        print(err["ctx"]["error"])


def mauvais_example() -> None:
    print("\n========================================")
    try:
        contact1 = AlienContact.model_validate({
            "contact_id": "AC_2024_001",
            "timestamp": "2026-12-17T14:36:00",
            "location": "Area 51, Nevada",
            "contact_type": "telepathic",
            "signal_strength": 8.5,
            "duration_minutes": 45,
            "witness_count": 2,
            "message_received": "Greetings from Zeta Reticuli",
            "is_verified": True
        })
        print("Valid contact report:")
        print(f"ID: {contact1.contact_id}")
        print(f"Type: {contact1.contact_type}")
        print(f"Location: {contact1.location}")
        print(f"Signal: {contact1.signal_strength}/10")
        print(f"Duration: {contact1.duration_minutes} minutes")
        print(f"Witnesses: {contact1.witness_count}")
        if contact1.message_received:
            print(f"Message: {contact1.message_received!r}")
    except ValidationError as e:
        err = e.errors()[0]
        print(err["ctx"]["error"])


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    bon_example()
    mauvais_example()
