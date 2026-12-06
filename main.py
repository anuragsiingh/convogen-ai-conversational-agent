''' LLM API key integration
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain what an API is in one simple sentence."
)

print(response.text)
'''
#Complete code with JSON output, pydantic validation and returning python object.
import os
from enum import Enum

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel,Field


load_dotenv()

'''JSON OUTPUT
class TicketAnalysis(BaseModel):
    category: str=Field(
        description="The category of the support ticket."
    )
    priority: str=Field(
        description="The urgency level of the support ticket."
    )
    summary: str=Field(
        description="A short summary of the issue."
    )'''

'''Strucutred response from enum'''
class TicketCategory(str, Enum):
    PAYMENT = "Payment"
    DELIVERY = "Delivery"
    ACCOUNT = "Account"
    TECHNICAL = "Technical"
    OTHER = "Other"


class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

class TicketAnalysis(BaseModel):
    category: str=Field(
        description="The category of the support ticket."
    )
    priority: str=Field(
        description="The urgency level of the support ticket."
    )
    summary: str=Field(
        description="A short summary of the issue."
    )

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

ticket = """
Customer says money was deducted from his account,
but the order was not created. He tried three times
and the issue is still happening.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=f"""
Analyze the following support ticket.

Ticket:
{ticket}

Classify the ticket and provide a short summary.
""",
    config={
        "response_mime_type": "application/json",
        "response_schema": TicketAnalysis,
    },
)

result = TicketAnalysis.model_validate_json(response.text)
print("Category:", result.category)
print("Priority:", result.priority)
print("Summary:", result.summary)
