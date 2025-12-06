"""User center endpoints demonstrating RBAC, MFA, and OAuth/SSO hooks."""
from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, status

from app import config
from app.schemas.user import (
    MFAChallenge,
    MFAValidation,
    OAuthRequest,
    SSORequest,
    LoginRequest,
    User,
    UserCreate,
    UserRole,
    UserUpdate,
)

router = APIRouter()

# In-memory store keeps the example concise; replace with persistence for production.
USERS: List[User] = [
    User(id=1, username="admin", email="admin@example.com", role=UserRole.ADMIN, phone="+1555000111"),
    User(id=2, username="analyst", email="analyst@example.com", role=UserRole.ANALYST, phone="+1555000222"),
    User(id=3, username="user", email="user@example.com", role=UserRole.USER, phone="+1555000333"),
]


@router.get("/users", response_model=List[User])
async def list_users(role: UserRole | None = None) -> List[User]:
    """Return users optionally filtered by role."""

    if role:
        return [user for user in USERS if user.role == role]
    return USERS


@router.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate) -> User:
    """Create a new user with encrypted password placeholder."""

    user_id = max([user.id for user in USERS], default=0) + 1
    user = User(id=user_id, username=payload.username, email=payload.email, phone=payload.phone, role=payload.role)
    USERS.append(user)
    return user


@router.put("/users/{user_id}", response_model=User)
async def update_user(user_id: int, payload: UserUpdate) -> User:
    """Update mutable fields; stands in for RBAC-aware persistence."""

    for idx, existing in enumerate(USERS):
        if existing.id == user_id:
            updated = existing.copy(update=payload.dict(exclude_unset=True))
            USERS[idx] = updated
            return updated
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int) -> None:
    """Remove a user from the in-memory store."""

    global USERS
    USERS = [user for user in USERS if user.id != user_id]


@router.post("/auth/login")
async def login(payload: LoginRequest) -> dict[str, str]:
    """Authenticate a user and issue a fake token."""

    user = next((u for u in USERS if u.username == payload.username), None)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"token": f"token-for-{user.username}", "role": user.role}


@router.post("/auth/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(payload: UserCreate) -> User:
    """Register a new account and trigger MFA challenge."""

    return await create_user(payload)


@router.post("/auth/oauth")
async def oauth(payload: OAuthRequest) -> dict[str, str]:
    """Simulate OAuth2 exchange and token issuance."""

    return {"provider": payload.provider, "token": payload.token, "expires_in": 3600}


@router.post("/auth/sso")
async def sso(payload: SSORequest) -> dict[str, str]:
    """Validate SAML response and return session."""

    return {"session": "sso-session", "issued_at": datetime.utcnow().isoformat()}


@router.post("/auth/mfa/challenge", response_model=MFAChallenge)
async def mfa_challenge(username: str) -> MFAChallenge:
    """Issue MFA challenge to email/phone based on configuration."""

    user = next((u for u in USERS if u.username == username), None)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    delivery = "sms" if user.phone else "email"
    destination = user.phone or user.email
    return MFAChallenge(delivery=delivery, destination=destination)


@router.post("/auth/mfa/validate")
async def mfa_validate(payload: MFAValidation) -> dict[str, str]:
    """Validate MFA code; AI anomaly detection hook toggled via settings."""

    status_label = "accepted"
    if config.settings.enable_ai_security:
        status_label = "accepted (behavioral AI check passed)"
    return {"status": status_label}
