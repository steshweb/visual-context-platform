from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.schemas import AuthResponse, TokenResponse, UserResponse
from app.auth.security import (
    create_access_token,
    create_refresh_token,
    hash_password,
    hash_refresh_token,
    verify_password,
)
from app.core.config import Settings
from app.models.refresh_session import RefreshSession
from app.models.user import User


def normalize_email(email: str) -> str:
    return email.strip().lower()


async def get_user_by_email(session: AsyncSession, email: str) -> User | None:
    result = await session.execute(select(User).where(User.email == normalize_email(email)))
    return result.scalar_one_or_none()


async def create_auth_response(
    session: AsyncSession,
    user: User,
    settings: Settings,
) -> tuple[AuthResponse, str]:
    refresh_token = create_refresh_token()
    refresh_session = RefreshSession(
        user_id=user.id,
        token_hash=hash_refresh_token(refresh_token),
        expires_at=datetime.now(UTC) + timedelta(days=settings.refresh_token_expire_days),
    )
    session.add(refresh_session)
    await session.commit()
    await session.refresh(user)

    access_token = create_access_token(user.id, settings)
    response = AuthResponse(
        user=UserResponse.model_validate(user),
        tokens=TokenResponse(
            access_token=access_token,
            expires_in=settings.access_token_expire_minutes * 60,
        ),
    )
    return response, refresh_token


async def register_user(
    session: AsyncSession,
    email: str,
    password: str,
    settings: Settings,
) -> tuple[AuthResponse, str]:
    user = User(email=normalize_email(email), password_hash=hash_password(password))
    session.add(user)

    try:
        await session.flush()
        response, refresh_token = await create_auth_response(session, user, settings)
    except IntegrityError as error:
        await session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this email already exists",
        ) from error

    return response, refresh_token


async def login_user(
    session: AsyncSession,
    email: str,
    password: str,
    settings: Settings,
) -> tuple[AuthResponse, str]:
    user = await get_user_by_email(session, email)
    if user is None or not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    return await create_auth_response(session, user, settings)


async def rotate_refresh_token(
    session: AsyncSession,
    refresh_token: str,
    settings: Settings,
) -> tuple[AuthResponse, str]:
    result = await session.execute(
        select(RefreshSession)
        .where(RefreshSession.token_hash == hash_refresh_token(refresh_token))
        .with_for_update()
    )
    refresh_session = result.scalar_one_or_none()
    now = datetime.now(UTC)

    if (
        refresh_session is None
        or refresh_session.revoked_at is not None
        or refresh_session.expires_at <= now
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )

    user = await session.get(User, refresh_session.user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User session is no longer valid",
        )

    refresh_session.revoked_at = now
    return await create_auth_response(session, user, settings)


async def revoke_refresh_token(session: AsyncSession, refresh_token: str) -> None:
    result = await session.execute(
        select(RefreshSession).where(RefreshSession.token_hash == hash_refresh_token(refresh_token))
    )
    refresh_session = result.scalar_one_or_none()
    if refresh_session is not None and refresh_session.revoked_at is None:
        refresh_session.revoked_at = datetime.now(UTC)
        await session.commit()
