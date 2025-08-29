from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich

from dotenv import load_dotenv
load_dotenv()

# ------------------ Airline Seat Preference Assistant ------------------ #

# Step 1: Context Model
class AirlineContext(BaseModel):
    name: str
    seat_preference: str      # window | middle | any
    travel_experience: str    # first_time | occasional | frequent | premium

# Step 2: Example User
airline_user = AirlineContext(
    name="Sara",
    seat_preference="window",        # try: "window" / "middle" / "any"
    travel_experience="first_time"   # try: "first_time" / "frequent" / "premium"
)

# Step 3: Dynamic Instructions
async def airline_instructions(ctx: RunContextWrapper[AirlineContext], agent: Agent):
    seat = ctx.context.seat_preference
    exp = ctx.context.travel_experience

    # Condition 1: Window + First-time
    if seat == "window" and exp == "first_time":
        return """
            Highlight the benefits of a window seat such as scenic views and comfort. 
            Reassure the user about flying for the first time with calming guidance.
        """

    # Condition 2: Middle + Frequent
    elif seat == "middle" and exp == "frequent":
        return """
            Acknowledge the compromise of a middle seat. 
            Suggest strategies like choosing extra-legroom rows or early boarding. 
            Offer aisle/window alternatives if available.
        """

    # Condition 3: Any + Premium
    elif seat == "any" and exp == "premium":
        return """
            Highlight luxury travel options, premium upgrades, 
            priority boarding, and lounge access. 
            Focus on comfort and exclusive benefits.
        """

    # Default Fallback
    else:
        return """
            Provide general seat selection guidance. 
            Adapt your tone based on the user's preferences and experience.
        """

# Step 4: Agent
airline_agent = Agent(
    name="AirlineSeatAssistant",
    instructions=airline_instructions,
)

# Step 5: Runner
async def main():
    with trace("Airline Seat Preference Assistant"):
        result = await Runner.run(
            airline_agent,
            "Which seat should I choose for my flight?",
            run_config=config,
            context=airline_user
        )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())








