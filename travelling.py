from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio, rich

from dotenv import load_dotenv
load_dotenv()

#  Travel Planning 

# Step 1: Context Model
class TravelContext(BaseModel):
    name: str
    trip_type: str         # adventure | cultural | business
    traveler_profile: str  # solo | family | executive

# Step 2: Example User
travel_user = TravelContext(
    name="Bilal",
    trip_type="adventure",      # try: adventure / cultural / business
    traveler_profile="solo"     # try: solo / family / executive
)

# Step 3: Dynamic Instructions
async def travel_instructions(ctx: RunContextWrapper[TravelContext], agent: Agent):
    trip = ctx.context.trip_type.strip().lower()
    profile = ctx.context.traveler_profile.strip().lower()

    # Case 1: Adventure + Solo
    if trip == "adventure" and profile == "solo":
        return """
            Recommend thrilling outdoor/adventure activities (hiking, rafting, trekking).
            Emphasize safety (solo travel tips, emergency contacts, travel insurance).
            Suggest hostels or group tours to meet new people.
        """

    # Case 2: Cultural + Family
    if trip == "cultural" and profile == "family":
        return """
            Focus on cultural & educational attractions (museums, heritage sites).
            Recommend kid-friendly interactive experiences (science centers, theme parks).
            Suggest family-friendly hotels or resorts with amenities.
        """

    # Case 3: Business + Executive
    if trip == "business" and profile == "executive":
        return """
            Emphasize efficiency and comfort: proximity to airports, 
            hotels with conference rooms, high-speed WiFi, and executive lounges.
            Highlight premium services (airport transfers, fast check-in, concierge).
        """

    # Default Fallback
    return f"""
        Provide a balanced travel plan for trip_type='{trip}' and traveler_profile='{profile}'.
        Mix activities, accommodations, and travel tips that suit this profile.
        Keep advice adaptable.
    """

# Step 4: Agent
travel_agent = Agent(
    name="TravelPlanner",
    instructions=travel_instructions,
)

# Step 5: Runner
async def main():
    with trace("Travel Planning Assistant"):
        result = await Runner.run(
            travel_agent,
            "Can you suggest a travel plan?",
            run_config=config,
            context=travel_user
        )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())