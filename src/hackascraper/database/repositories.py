from sqlalchemy.orm import Session
from sqlalchemy import select
from models import Channel, Hackathon
from datetime import datetime

class ChannelRepository:
    def __init__(self, session: Session):
        self.session = session

    def _get(self, handle: str):
        stm = select(Channel).where(Channel.handle == handle)
        return self.session.scalars(stm).one()

    def get_last_seen_time(self, *, channel_name: str):
        stm = select(Channel.last_seen_sent_time).where(Channel.handle == channel_name)
        return self.session.scalars(stm).one()

    def set_last_seen_time(self, *, channel_name: str, time: datetime):
        self._get(channel_name).last_seen_sent_time = time
        
    def add_channel(self, *, channel_name: str):
        channel = Channel(handle=channel_name)
        self.session.add(channel)
        
    def remove_channel(self, *, channel_name: str):
        channel = self._get(channel_name)
        self.session.delete(channel)
        

class HackathonRepository:
    def __init__(self, session: Session):
        self.session = session

    def _get(self, name):
        stm = select(Hackathon).where(Hackathon.name == name)
        return self.session.scalars(stm).one()

    def add_hackathon(self, *, name: str, description: str, 
                      location: list[str] | None, date: datetime | None, 
                      regestration_link: str | None, source_link: str):
         
         hackathon = Hackathon(name=name, description=description, 
                               location=location, start_date=date, 
                               regestration_link=regestration_link, source_links=[source_link])
         self.session.add(hackathon)

    def change_location(self, *, hackathon_name: str, 
                        new_location: list[str], source_link: str):
        
        hackathon = self._get(hackathon_name)
        hackathon.location = new_location
        hackathon.source_links.append(source_link)

    def change_start_date(self, *, hackathon_name: str,
                          new_date: datetime, source_link: str):

        hackathon = self._get(hackathon_name)
        hackathon.start_date = new_date
        hackathon.source_link.append(source_link)

    def add_regestration_link(self, *, hackathon_name: str, link: str):
        hackathon = self._get(hackathon_name)
        hackathon.regestration_link = link

    def get_by_name(self, *, hackathon_name: str):
        try:
            hackathon = self._get(hackathon_name)
        except:
            hackathon = None

        return hackathon

    def get_all_hackathons(self):
        stm = select(Hackathon).where(Hackathon.start_date > datetime.now())
        return self.session.scalars(stm).all()

        

