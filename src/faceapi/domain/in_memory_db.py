import random
from typing import Dict, Any, Union

# Define the type alias for clarity
STORE_TYPE = Dict[int, Dict[str, Union[str, int]]]

# It is loaded once and persists in memory.
# Simple in-memory store; keys are string UUIDs
STORE: dict[str, dict] = {}

