from datetime import date
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


# ✅ Schéma pour un PV
class PV(BaseModel):
    id: str | None = None
    nom: str
    titre: str
    date: str
    
    class Config:
        from_attributes = True

# ✅ Schéma pour une réunion
class Reunion(BaseModel):
    id: str | int 
    date: str
    pv: PV | None = None
    
    class Config:
        from_attributes = True

# ✅ Schéma pour un membre UM5
class MembreUM5(BaseModel):
    id: str | None = Field(default_factory=lambda: str(uuid4()))
    nom: str
    email: str | None = ''              # ← EmailStr → str, optionnel
    etablissement: str | None = ''  
    
    class Config:
        from_attributes = True

# ✅ Schéma pour un membre partenaire
class MembrePartenaire(BaseModel):
    id: str | None = Field(default_factory=lambda: str(uuid4()))
    nom: str
    email: str | None = ''              # ← EmailStr → str, optionnel
    organisme: str | None = ''    
    
    class Config:
        from_attributes = True

# ✅ Schema pour créer un comité
class ComiteCreate(BaseModel):
    type: str
    frequence: str | None = None
    convention_id: UUID
    taches: list[str] = []
    reunions: list[Reunion] = []
    date_debut: date | None = None
    prochaine_reunion: date | None = None
    membres_um5: list[MembreUM5] = []
    membres_partenaires: list[MembrePartenaire] = []

# ✅ Schema pour modifier un comité - AVEC reunions (Any pour flexibilité)
class ComiteUpdate(BaseModel):
    type: str | None = None
    frequence: str | None = None
    taches: list[str] | None = None
    reunions: Any | None = None  # ✅ Utiliser Any pour accepter tout format
    date_debut: date | None = None
    prochaine_reunion: date | None = None
    membres_um5: list[MembreUM5] | None = None
    membres_partenaires: list[MembrePartenaire] | None = None

# ✅ Schema pour retourner un comité
class ComiteResponse(BaseModel):
    id: UUID
    type: str
    frequence: str | None = None
    convention_id: UUID
    taches: list[str] = []
    reunions: list[Reunion] = []
    date_debut: date | None = None
    prochaine_reunion: date | None = None
    membres_um5: list[MembreUM5] = []
    membres_partenaires: list[MembrePartenaire] = []

    class Config:
        from_attributes = True