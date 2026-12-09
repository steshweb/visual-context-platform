from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.collections.schemas import CollectionCreate, CollectionUpdate
from app.models.collection import Collection


async def list_collections(session: AsyncSession, user_id: UUID) -> list[Collection]:
    result = await session.execute(
        select(Collection)
        .where(Collection.user_id == user_id)
        .order_by(Collection.created_at.desc())
    )
    return list(result.scalars().all())


async def get_collection(
    session: AsyncSession,
    collection_id: UUID,
    user_id: UUID,
) -> Collection:
    result = await session.execute(
        select(Collection).where(
            Collection.id == collection_id,
            Collection.user_id == user_id,
        )
    )
    collection = result.scalar_one_or_none()
    if collection is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Collection not found",
        )

    return collection


async def create_collection(
    session: AsyncSession,
    user_id: UUID,
    payload: CollectionCreate,
) -> Collection:
    collection = Collection(
        user_id=user_id,
        name=payload.name.strip(),
        description=payload.description,
    )
    session.add(collection)
    await session.commit()
    await session.refresh(collection)
    return collection


async def update_collection(
    session: AsyncSession,
    collection_id: UUID,
    user_id: UUID,
    payload: CollectionUpdate,
) -> Collection:
    collection = await get_collection(session, collection_id, user_id)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(collection, field, value.strip() if field == "name" and value else value)

    await session.commit()
    await session.refresh(collection)
    return collection


async def delete_collection(
    session: AsyncSession,
    collection_id: UUID,
    user_id: UUID,
) -> None:
    collection = await get_collection(session, collection_id, user_id)
    await session.delete(collection)
    await session.commit()
