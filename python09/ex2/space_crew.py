#!/usr/bin/env python3

from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum


class CrewRanks(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: CrewRanks
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validating_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        if not any(c.rank in (CrewRanks.CAPTAIN, CrewRanks.COMMANDER)
                   for c in self.crew):
            raise ValueError("Mission must have at least one Commander "
                             "or Captain")
        if self.duration_days > 365:
            crew_size = len(self.crew)
            experienced = sum(1 for c in self.crew if c.years_experience >= 5)
            if experienced < crew_size / 2:
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")
        if not all(c.is_active for c in self.crew):
            raise ValueError("All crew members must be active")
        return self


def good_example() -> None:
    print("=========================================")
    try:
        mission1 = SpaceMission.model_validate({
            "mission_id": "M2026_MARS",
            "mission_name": "Mars Colony Establishment",
            "destination": "Mars",
            "launch_date": "2026-12-17T14:36:00",
            "duration_days": 900,
            "crew": [
                {
                    "member_id": "ID001",
                    "name": "Sarah Connor",
                    "rank": "commander",
                    "age": 55,
                    "specialization": "Mission Command",
                    "years_experience": 30,
                    "is_active": True,
                },
                {
                    "member_id": "ID002",
                    "name": "John Smith",
                    "rank": "lieutenant",
                    "age": 35,
                    "specialization": "Navigation",
                    "years_experience": 15,
                    "is_active": True,
                },
                {
                    "member_id": "ID003",
                    "name": "Alice Johnson",
                    "rank": "officer",
                    "age": 20,
                    "specialization": "Engineering",
                    "years_experience": 2,
                    "is_active": True,
                }],
            "mission_status": "planned",
            "budget_millions": 2500.0,
        })
        print("Valid mission created:")
        print(f"Mission: {mission1.mission_name}")
        print(f"ID: {mission1.mission_id}")
        print(f"Destination: {mission1.destination}")
        print(f"Duration: {mission1.duration_days} days")
        print(f"Budget: ${mission1.budget_millions}M")
        print(f"Crew size: {len(mission1.crew)}")
        print("Crew members:")
        for c in mission1.crew:
            print(f"- {c.name} ({c.rank.value}) - {c.specialization}")
    except ValidationError as e:
        err = e.errors()[0]
        if err["type"] == "value_error":
            print(err["ctx"]["error"])
        else:
            print(err["msg"])


def bad_example() -> None:
    print("\n=========================================")
    print("Expected validation error:")
    try:
        mission2 = SpaceMission.model_validate({
            "mission_id": "M2026_MARS",
            "mission_name": "Mars Colony Establishment",
            "destination": "Mars",
            "launch_date": "2026-12-17T14:36:00",
            "duration_days": 900,
            "crew": [
                {
                    "member_id": "ID001",
                    "name": "Sarah Connor",
                    "rank": "officer",
                    "age": 55,
                    "specialization": "Mission Command",
                    "years_experience": 30,
                    "is_active": True,
                },
                {
                    "member_id": "ID002",
                    "name": "John Smith",
                    "rank": "lieutenant",
                    "age": 35,
                    "specialization": "Navigation",
                    "years_experience": 15,
                    "is_active": True,
                }],
            "mission_status": "planned",
            "budget_millions": 2500.0,
        })
        print(mission2)
    except ValidationError as e:
        err = e.errors()[0]
        if err["type"] == "value_error":
            print(err["ctx"]["error"])
        else:
            print(err["msg"])


if __name__ == "__main__":
    print("Space Mission Crew Validation")
    good_example()
    bad_example()
