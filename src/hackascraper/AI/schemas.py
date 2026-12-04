from pydantic import BaseModel

class HackathonInfo(BaseModel):
    name: str
    description: str | None
    location: list[str] | None
    date: str | None
    regestration_link: str | None

class Hackathon(HackathonInfo):
    source_link: str


class PostType(BaseModel):
    is_hackathon: bool


