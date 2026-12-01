from pydantic import BaseModel

class HackathonInfo(BaseModel):
    name: str
    description: str | None
    location: str | None
    date: str | None
    regestration_link: str | None

class Hackathon(HackathonInfo):
    source_link: str
    
    


