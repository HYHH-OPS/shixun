"""Pydantic schemas for user and authentication flows."""
from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserRole(str, Enum):
    ADMIN = "admin"
    ANALYST = "analyst"
    USER = "user"


class User(BaseModel):
    id: int
    username: str
    email: EmailStr
    phone: str | None = None
    role: UserRole = UserRole.USER
    is_active: bool = True


class UserCreate(BaseModel):
    username: str
    password: str = Field(..., min_length=8)
    email: EmailStr
    phone: Optional[str] = None
    role: UserRole = UserRole.USER


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


class LoginRequest(BaseModel):
    username: str
    password: str


class OAuthRequest(BaseModel):
    provider: str
    token: str


class SSORequest(BaseModel):
    saml_response: str


class MFAChallenge(BaseModel):
    delivery: str
    destination: str


class MFAValidation(BaseModel):
    code: str
