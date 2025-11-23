from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
from pydantic import BaseModel

class Person(BaseModel):
    name:str
    telephone:str
    wishlist:Optional[List[str]]

class Allocations(BaseModel):
    giver:Person
    recipient:Person


