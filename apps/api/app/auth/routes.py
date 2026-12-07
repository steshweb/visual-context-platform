from typing import Annotated

from fastapi import APIRouter, Cookie, Depends, Response, status

from app.auth.dependencies import CurrentUser, DatabaseSession
from app.auth.schemas import AuthResponse, CredentialsRequest, UserResponse
from app.auth.service import (
    login_user,
    register_user,
    revoke_refresh_token,
    rotate_refresh_token,
)
from app.core.config import Settings, get_settings

router = APIRouter(prefix="/auth", tags=["auth"])
SettingsDependency = Annotated[Settings, Depends(get_settings)]


def set_refresh_cookie(response: Response, token: str, settings: Settings) -> None:
    response.set_cookie(
        key=settings.auth_cookie_name,
        value=token,
        httponly=True,
        secure=settings.auth_cookie_secure,
        samesite=settings.auth_cookie_samesite,
        max_age=settings.refresh_token_max_age_seconds,
        path="/auth",
    )


def clear_refresh_cookie(response: Response, settings: Settings) -> None:
    response.delete_cookie(key=settings.auth_cookie_name, path="/auth")


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(
    payload: CredentialsRequest,
    response: Response,
    session: DatabaseSession,
    settings: SettingsDependency,
) -> AuthResponse:
    auth_response, refresh_token = await register_user(
        session,
        str(payload.email),
        payload.password,
        settings,
    )
    set_refresh_cookie(response, refresh_token, settings)
    return auth_response


@router.post("/login", response_model=AuthResponse)
async def login(
    payload: CredentialsRequest,
    response: Response,
    session: DatabaseSession,
    settings: SettingsDependency,
) -> AuthResponse:
    auth_response, refresh_token = await login_user(
        session,
        str(payload.email),
        payload.password,
        settings,
    )
    set_refresh_cookie(response, refresh_token, settings)
    return auth_response


@router.post("/refresh", response_model=AuthResponse)
async def refresh(
    response: Response,
    session: DatabaseSession,
    settings: SettingsDependency,
    refresh_token: Annotated[str | None, Cookie()] = None,
) -> AuthResponse:
    auth_response, rotated_token = await rotate_refresh_token(
        session,
        refresh_token or "",
        settings,
    )
    set_refresh_cookie(response, rotated_token, settings)
    return auth_response


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    session: DatabaseSession,
    settings: SettingsDependency,
    refresh_token: Annotated[str | None, Cookie()] = None,
) -> Response:
    response = Response(status_code=status.HTTP_204_NO_CONTENT)
    if refresh_token:
        await revoke_refresh_token(session, refresh_token)
    clear_refresh_cookie(response, settings)
    return response


@router.get("/me", response_model=UserResponse)
async def me(user: CurrentUser) -> UserResponse:
    return UserResponse.model_validate(user)
