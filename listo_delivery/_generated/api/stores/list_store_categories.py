from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.category_list import CategoryList
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    store_id: str,
    *,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/stores/{store_id}/categories".format(
            store_id=quote(str(store_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CategoryList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = CategoryList.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CategoryList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
) -> Response[CategoryList | ErrorResponse]:
    """List a store's menu sections

     The sections of the menu, keyset-paginated, in the menu's own order:
    lowest `position` first, and sections that share a position in the
    order they were created. (The other lists of this API page newest
    first; this one does not.) A section is addressed by its name when you
    create or move a dish.

    Args:
        store_id (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CategoryList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
) -> CategoryList | ErrorResponse | None:
    """List a store's menu sections

     The sections of the menu, keyset-paginated, in the menu's own order:
    lowest `position` first, and sections that share a position in the
    order they were created. (The other lists of this API page newest
    first; this one does not.) A section is addressed by its name when you
    create or move a dish.

    Args:
        store_id (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CategoryList | ErrorResponse
    """

    return sync_detailed(
        store_id=store_id,
        client=client,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
) -> Response[CategoryList | ErrorResponse]:
    """List a store's menu sections

     The sections of the menu, keyset-paginated, in the menu's own order:
    lowest `position` first, and sections that share a position in the
    order they were created. (The other lists of this API page newest
    first; this one does not.) A section is addressed by its name when you
    create or move a dish.

    Args:
        store_id (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CategoryList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
) -> CategoryList | ErrorResponse | None:
    """List a store's menu sections

     The sections of the menu, keyset-paginated, in the menu's own order:
    lowest `position` first, and sections that share a position in the
    order they were created. (The other lists of this API page newest
    first; this one does not.) A section is addressed by its name when you
    create or move a dish.

    Args:
        store_id (str):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CategoryList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            store_id=store_id,
            client=client,
            cursor=cursor,
        )
    ).parsed
