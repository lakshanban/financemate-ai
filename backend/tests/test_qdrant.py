
from unittest.mock import AsyncMock

import pytest

from app.core.config import settings
from app.integrations.qdrant.collections import (
    ensure_financial_documents_collection,
)


@pytest.mark.asyncio
async def test_create_collection_when_missing():
    client = AsyncMock()

    client.collection_exists.return_value = False

    await ensure_financial_documents_collection(client)

    client.collection_exists.assert_awaited_once_with(
        collection_name=settings.QDRANT_COLLECTION
    )

    client.create_collection.assert_awaited_once()


@pytest.mark.asyncio
async def test_skip_collection_creation_when_existing():
    client = AsyncMock()

    client.collection_exists.return_value = True

    await ensure_financial_documents_collection(client)

    client.collection_exists.assert_awaited_once_with(
        collection_name=settings.QDRANT_COLLECTION
    )

    client.create_collection.assert_not_awaited()

