from uuid import UUID

from pydantic import AliasChoices, BaseModel, EmailStr, Field


# ═══════════════════════════════════════════════════════════
# Créer un utilisateur
# ═══════════════════════════════════════════════════════════
class UserCreate(BaseModel):
    nom: str
    prenom: str | None = None             # ⬅️ AJOUTÉ
    email: EmailStr
    mot_de_passe: str = Field(..., validation_alias=AliasChoices('mot_de_passe', 'password'))
    role: str = "charge_partenariat"
    is_admin: bool = False
    telephone: str | None = None          # ⬅️ AJOUTÉ
    actif: bool | None = True             # ⬅️ AJOUTÉ

    class Config:
        populate_by_name = True


# ═══════════════════════════════════════════════════════════
# Modifier un utilisateur
# ═══════════════════════════════════════════════════════════
class UserUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None             # ⬅️ AJOUTÉ
    email: EmailStr | None = None
    role: str | None = None
    is_admin: bool | None = None
    telephone: str | None = None          # ⬅️ AJOUTÉ
    actif: bool | None = None             # ⬅️ AJOUTÉ


# ═══════════════════════════════════════════════════════════
# Retour d'un utilisateur
# ═══════════════════════════════════════════════════════════
class UserResponse(BaseModel):
    id: UUID
    nom: str
    prenom: str | None = None             # ⬅️ AJOUTÉ
    email: str
    role: str
    is_admin: bool
    premiere_connexion: bool
    telephone: str | None = None          # ⬅️ AJOUTÉ
    actif: bool | None = True             # ⬅️ AJOUTÉ

    class Config:
        from_attributes = True


# ═══════════════════════════════════════════════════════════
# Login
# ═══════════════════════════════════════════════════════════
class LoginSchema(BaseModel):
    email: EmailStr
    mot_de_passe: str


# ═══════════════════════════════════════════════════════════
# Changer mot de passe
# ═══════════════════════════════════════════════════════════
class ChangePasswordSchema(BaseModel):
    ancien_mot_de_passe: str
    nouveau_mot_de_passe: str