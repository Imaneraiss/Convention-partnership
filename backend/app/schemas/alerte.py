from datetime import date
from uuid import UUID

from pydantic import BaseModel


# Schema pour créer une alerte manuelle
class AlerteCreate(BaseModel):
    date_declenchement: date
    objet: str
    convention_id: UUID | None = None
    destinataires: list[UUID] = []  # liste des user_id

# Schema pour modifier une alerte manuelle
class AlerteUpdate(BaseModel):
    date_declenchement: date | None = None
    objet: str | None = None
    destinataires: list[UUID] | None = None

# Schema pour marquer une alerte comme traitée
class AlerteTraitee(BaseModel):
    traitee: bool = True

# Schema pour retourner une alerte au frontend
class AlerteResponse(BaseModel):
    id: UUID
    type_alerte: str
    date_declenchement: date
    objet: str | None = None
    envoyee: bool
    traitee: bool
    convention_id: UUID | None = None
    comite_id: UUID | None = None  
    created_by: UUID | None = None 
    class Config:
        from_attributes = True