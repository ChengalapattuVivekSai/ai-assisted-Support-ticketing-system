# Schemas:

# Validate input

# Control output

# Protect DB models

# Never expose DB models directly to users.

# This is the most important distinction 👇

# DB Model = What the database allows
# Schema = What the API allows

# They are NOT the same.

from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    description: str

class TicketResponse(BaseModel):
    id: str
    title: str
    description: str
    status: str
