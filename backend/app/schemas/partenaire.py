from uuid import UUID

from pydantic import BaseModel


class PartenaireBase(BaseModel):
    nom: str
    type: str  # ONG, PRIVE, PUBLIC, SEMI_PUBLIC
    ville: str | None = None
    region: str | None = None
    pays: str | None = None

class PartenaireCreate(PartenaireBase):
    convention_id: UUID

class PartenaireUpdate(BaseModel):
    nom: str | None = None
    type: str | None = None
    ville: str | None = None
    region: str | None = None
    pays: str | None = None
    signataire: str | None = None
    convention_id: UUID | None = None

class PartenaireResponse(PartenaireBase):
    id: UUID
    convention_id: UUID

    class Config:
        from_attributes = True