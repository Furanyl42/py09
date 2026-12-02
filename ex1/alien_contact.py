try:
    from datetime import datetime
    from enum import Enum

    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError as e:
    print(f"Module not found: {e}")
    exit()


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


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
    def check_contact_id(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start "AC"')
        return self

    @model_validator(mode="after")
    def check_physical_contact_is_verified(self) -> "AlienContact":
        if self.contact_type is ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")
        return self

    @model_validator(mode="after")
    def check_telepathic_contact_witness_count(self) -> "AlienContact":
        if (
            self.contact_type is ContactType.telepathic
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        return self

    @model_validator(mode="after")
    def check_strong_signal_received_message(self) -> "AlienContact":
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages"
            )
        return self

    @model_validator(mode="after")
    def notify_created(self) -> "AlienContact":
        print("Valid contact report:")
        print(f"ID: {self.contact_id}")
        print(f"Type: {self.contact_type}")
        print(f"Location: {self.location}")
        print(f"Signal: {self.signal_strength}/10")
        print(f"Duration: {self.duration_minutes} minutes")
        print(f"Witnesses: {self.witness_count}")
        if self.message_received:
            print(f"Message: '{self.message_received}'")
        return self


def alien_contact() -> None:
    print("Alien Contact Log Validation")
    print("======================================")
    AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime.now(),
        contact_type=ContactType.radio,
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
    )
    print("\n======================================")
    print("Expected validation error:")
    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime.now(),
            contact_type=ContactType.telepathic,
            location="Area 52, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=1,
            message_received="something...",
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    alien_contact()
