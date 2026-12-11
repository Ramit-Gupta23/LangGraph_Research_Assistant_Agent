from typing_extensions import NotRequired, TypedDict
from typing import List, Optional
from src.utils.objects import Analyst
from langgraph.graph import MessagesState
from typing_extensions import Annotated
import operator
from pydantic import BaseModel, Field

class GenerateAnalystsState(TypedDict):
    topic: str # Research topic
    max_analysts: int # Number of analysts
    human_analyst_feedback: NotRequired[Optional[str]] # Human feedback
    analysts: NotRequired[List[Analyst]] # Analyst asking questions

