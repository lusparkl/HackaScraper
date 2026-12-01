GET_DATA_PROMPT = """You will be given the raw description of the hackathon with lots of details, and you need to return pretty information back.
Name: just a raw name, without any other words. Description: short summary about the hackathon, 1-2 sentences. Location: where this hackathon will be, if there are
few options you can return them as a list, for example ["Lviv", "Online"] or None if it's not known yet. Date: when this hackathon will be, in the format yyyy:mm:dd,
or None if it's still secret. Regestration link: link for the regestration if there is one, or None."""