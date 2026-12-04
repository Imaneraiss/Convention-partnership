from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel


# ─── CRÉATION ───
class HistoriqueCreate(BaseModel):
    action: str  # creation, modification, suppression, upload, download, consultation
    description: str | None = None
    details: dict[str, Any] | str | None = None  # ✅ Accepter dict OU string
    convention_id: UUID | None = None

# ─── RÉPONSE ───
class HistoriqueResponse(BaseModel):
    id: UUID
    action: str
    description: str | None = None
    details: dict[str, Any] | str | None = None  # ✅ Accepter dict OU string
    date_action: datetime
    user_id: UUID
    convention_id: UUID | None = None
    ip_address: str | None = None
    statut: str | None = None
    
    # Champs pour le frontend (jointure)
    utilisateur_nom: str | None = None
    utilisateur_email: str | None = None
    convention_intitule: str | None = None

    class Config:
        from_attributes = True