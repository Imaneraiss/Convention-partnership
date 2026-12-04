from datetime import date
from uuid import UUID

from pydantic import BaseModel

from app.schemas.comite import ComiteResponse
from app.schemas.partenaire import PartenaireResponse


class ConventionBase(BaseModel):
    intitule: str
    date_signature: date | None = None 
    date_expiration: date | None = None
    duree_annees: int | None = None  # 🆕 NOUVEAU
    mode_renouvellement: str | None = None
    signataire_um5: str
    signataire_um5_autre: str | None = None
    signataire_partenaire: str | None = None
    signataire_partenaire_autre: str | None = None
    avec_budget: bool = False
    validation_conseil: bool = False
    formation_continue: bool = False
    expiree_manuellement: bool = False  # ✅ AJOUTER
    mots_cles: list[str] = []
    articles: dict = {}
    articles_personnalises: list[dict] = []
    statut: str = "EN_COURS"
    signe: bool = False

class ConventionCreate(ConventionBase):
    pass

class ConventionUpdate(BaseModel):
    intitule: str | None = None
    date_signature: date | None = None
    date_expiration: date | None = None
    duree_annees: int | None = None  # 🆕 NOUVEAU
    mode_renouvellement: str | None = None
    signataire_um5: str | None = None
    signataire_um5_autre: str | None = None
    signataire_partenaire: str | None = None
    signataire_partenaire_autre: str | None = None
    avec_budget: bool | None = None
    validation_conseil: bool | None = None
    formation_continue: bool | None = None
    expiree_manuellement: bool | None = None  # ✅ AJOUTER
    mots_cles: list[str] | None = None
    articles: dict | None = None
    articles_personnalises: list[dict] | None = None
    statut: str | None = None
    signe: bool | None = None

class ConventionResponse(ConventionBase):
    id: UUID
    numero_reference: str
    user_id: UUID
    duree_annees: int | None = None  
    partenaires: list[PartenaireResponse] = []  
    comites: list[ComiteResponse] = []         
    expiree_manuellement: bool = False
    signe: bool = False  
    
    class Config:
        from_attributes = True