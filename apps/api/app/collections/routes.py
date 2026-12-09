from uuid import UUID

from fastapi import APIRouter, Response, status

from app.auth.dependencies import CurrentUser, DatabaseSession
from app.collections.schemas import CollectionCreate, CollectionResponse, CollectionUpdate
from app.collections.service import (
    create_collection,
    delete_collection,
    get_collection,
    list_collections,
    update_collection,
)

router = APIRouter(prefix="/collections", tags=["collections"])


@router.get("", response_model=list[CollectionResponse])
async def get_collections(
    user: CurrentUser,
    session: DatabaseSession,
) -> list[CollectionResponse]:
    collections = await list_collections(session, user.id)
    return [CollectionResponse.model_validate(collection) for collection in collections]


@router.post("", response_model=CollectionResponse, status_code=status.HTTP_201_CREATED)
async def create(
    payload: CollectionCreate,
    user: CurrentUser,
    session: DatabaseSession,
) -> CollectionResponse:
    collection = await create_collection(session, user.id, payload)
    return CollectionResponse.model_validate(collection)


@router.get("/{collection_id}", response_model=CollectionResponse)
async def get_one(
    collection_id: UUID,
    user: CurrentUser,
    session: DatabaseSession,
) -> CollectionResponse:
    collection = await get_collection(session, collection_id, user.id)
    return CollectionResponse.model_validate(collection)


@router.patch("/{collection_id}", response_model=CollectionResponse)
async def update(
    collection_id: UUID,
    payload: CollectionUpdate,
    user: CurrentUser,
    session: DatabaseSession,
) -> CollectionResponse:
    collection = await update_collection(session, collection_id, user.id, payload)
    return CollectionResponse.model_validate(collection)


@router.delete("/{collection_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete(
    collection_id: UUID,
    user: CurrentUser,
    session: DatabaseSession,
) -> Response:
    await delete_collection(session, collection_id, user.id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
