from typing_extensions import is_protocol

from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime


class SpaceStationModel(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)

    @model_validator(mode="after")
    def notify_created(self) -> "SpaceStationModel":
        print("Valid station created:")
        print(f"ID: {self.station_id}")
        print(f"Name: {self.name}")
        print(f"Crew: {self.crew_size} people")
        print(f"Power: {self.power_level}%")
        print(f"Oxygen: {self.oxygen_level}%")
        if self.is_operational:
            print("Status: Operational")
        else:
            print("Status: Not Operational")
        if self.notes is not None:
            print(f"Notes: {self.notes}")
        return self


def space_station() -> None:
    print("Space Station Data Validation")
    print("========================================")

    valid_station = SpaceStationModel(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime.now(),
        is_operational=True,
    )

    print("\n========================================")
    print("Expected validation Error:")
    try:
        invalid_station = SpaceStationModel(
            station_id="ISS002",
            name="International Space Station",
            crew_size=21,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
            is_operational=False,
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    space_station()
