from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich

from dotenv import load_dotenv
load_dotenv()

# ------------------ Medical Consultation Assistant ------------------ #

# Step 1: Context Model
class MedicalContext(BaseModel):
    name: str
    user_type: str   # patient | medical_student | doctor

# Step 2: Example User
medical_user = MedicalContext(
    name="Ahmed",
    user_type="patient"   # Try: "patient", "medical_student", "doctor"
)

# Step 3: Dynamic Instructions
async def medical_instructions(ctx: RunContextWrapper[MedicalContext], agent: Agent):
    if ctx.context.user_type == "patient":
        return """
            Use simple, everyday language. Avoid medical jargon. 
            Be empathetic and reassuring. Explain medical terms in layman's words.
        """
    elif ctx.context.user_type == "medical_student":
        return """
            Use moderate medical terminology, but also explain each term. 
            Provide learning opportunities in your answer.
        """
    elif ctx.context.user_type == "doctor":
        return """
            Use full medical terminology, abbreviations, and clinical language. 
            Be concise and professional.
        """

# Step 4: Agent
medical_agent = Agent(
    name="MedicalConsultant",
    instructions=medical_instructions,
)

# Step 5: Runner
async def main():
    with trace("Medical Consultation Assistant"):
        result = await Runner.run(
            medical_agent,
            "What are the symptoms of danger flu?",
            run_config=config,
            context=medical_user
        )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())











