#!/usr/bin/env python3

from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    try:
        station1 = SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": "6",
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2026-12-17T14:36:00",
            "is_operational": True,
            "notes": "Everything good onboard, space is cold!"
        })
        print("Valid station created:")
        print(f"ID: {station1.station_id}")
        print(f"Name: {station1.name}")
        print(f"Crew: {station1.crew_size} people")
        print(f"Power: {station1.power_level}%")
        print(f"Oxygen: {station1.oxygen_level}%")
        if station1.is_operational:
            print("Status: Operational")
        else:
            print("Status: Kaput")
        if station1.notes:
            print(f"Message: {station1.notes!r}")
    except ValidationError as e:
        print(e.errors()[0]["msg"])

    print("\n========================================")
    print("Expected validation error:")
    try:
        station2 = SpaceStation.model_validate({
            "station_id": "ISS006",
            "name": "International Dump Station",
            "crew_size": 25,
            "power_level": 0.5,
            "oxygen_level": 0.3,
            "last_maintenance": "2011-11-11T23:36:00",
            "is_operational": False,
        })
        print(station2)
    except ValidationError as e:
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
