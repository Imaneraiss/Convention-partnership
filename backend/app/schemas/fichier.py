from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


# Schema pour retourner un fichier au frontend
class FichierResponse(BaseModel):
    id: UUID
    nom_fichier: str
    type_fichier: str | None = None
    taille: int | None = None  # ✅ AJOUTER ce champ
    chemin: str
    uploaded_at: datetime
    convention_id: UUID | None = None
    budget_id: UUID | None = None
    comite_id: UUID | None = None

    class Config:
        from_attributes = True