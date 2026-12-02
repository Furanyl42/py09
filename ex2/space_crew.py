try:
    from datetime import datetime
    from enum import Enum

    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError as e:
    print(f"Module not found: {e}")
    exit()


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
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
    def check_mission_id(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        return self

    @model_validator(mode="after")
    def check_has_boss(self) -> "SpaceMission":
        hasboss = False
        for member in self.crew:
            if member.rank is Rank.commander or member.rank is Rank.captain:
                hasboss = True
        if not hasboss:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        return self

    @model_validator(mode="after")
    def check_experienced_crew_for_long_mission(self) -> "SpaceMission":
        if self.duration_days > 365:
            experienced_count = 0
            for member in self.crew:
                if member.years_experience >= 5:
                    experienced_count += 1
            if not experienced_count >= len(self.crew) / 2:
                raise ValueError(
                    "Long missions (> 365 days) need 50%"
                    " experienced crew (5+ years)"
                )
        return self

    @model_validator(mode="after")
    def check_crew_is_active(self) -> "SpaceMission":
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self

    @model_validator(mode="after")
    def notify_created(self) -> "SpaceMission":
        print("Valid mission created:")
        print(f"Mission: {self.mission_name}")
        print(f"ID: {self.mission_id}")
        print(f"Destination: {self.destination}")
        print(f"Duration: {self.duration_days} days")
        print(f"Budget: ${self.budget_millions}M")
        print(f"Crew size: {len(self.crew)}")
        print("Crew members:")
        for member in self.crew:
            print(f"- {member.name} ({member.rank}) - {member.specialization}")
        return self


def space_crew() -> None:
    print("Space Mission Crew Validation")
    print("======================================")
    SpaceMission(
        mission_name="Mars Colony Establishment",
        mission_id="M2024_MARS",
        destination="Mars",
        duration_days=900,
        budget_millions=2500,
        launch_date=datetime.now(),
        crew=[
            CrewMember(
                member_id="007",
                name="Sarah Connor",
                rank=Rank.commander,
                age=25,
                specialization="Mission Command",
                years_experience=7,
                is_active=True,
            ),
            CrewMember(
                member_id="008",
                name="John Smith",
                rank=Rank.lieutenant,
                age=25,
                specialization="Navigation",
                years_experience=7,
                is_active=True,
            ),
            CrewMember(
                member_id="009",
                name="Alice Johnson",
                rank=Rank.officer,
                age=25,
                specialization="Engineering",
                years_experience=7,
                is_active=True,
            ),
        ],
    )

    print("\n======================================")
    print("Expected validation error:")
    try:
        SpaceMission(
            mission_name="Jupiter Colony Establishment",
            mission_id="M2024_JUPITER",
            destination="Jupiter",
            duration_days=900,
            budget_millions=2500,
            launch_date=datetime.now(),
            crew=[
                CrewMember(
                    member_id="009",
                    name="Alice Johnson",
                    rank=Rank.officer,
                    age=25,
                    specialization="Engineering",
                    years_experience=7,
                    is_active=True,
                ),
            ],
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    space_crew()
