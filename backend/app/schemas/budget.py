from uuid import UUID

from pydantic import BaseModel


class BudgetCreate(BaseModel):
    montant: float | None = None
    modalites_paiement: str | None = None
    budget_recu: str | None = None
    montant_depense: float = 0.0
    reste_a_payer: float = 0.0
    commentaire: str | None = None
    devise: str | None = "MAD"  # ← ajoute ça
    convention_id: UUID

class BudgetUpdate(BaseModel):
    montant: float | None = None
    modalites_paiement: str | None = None
    budget_recu: str | None = None
    montant_depense: float | None = None
    reste_a_payer: float | None = None
    commentaire: str | None = None
    devise: str | None = None  # ← ajoute ça

class BudgetResponse(BaseModel):
    id: UUID
    montant: float | None = None
    modalites_paiement: str | None = None
    budget_recu: str | None = None
    montant_depense: float
    reste_a_payer: float
    commentaire: str | None = None
    devise: str | None = "MAD"  # ← ajoute ça
    convention_id: UUID

    class Config:
        from_attributes = True