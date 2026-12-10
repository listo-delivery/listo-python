from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.product_list import ProductList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    store_id: str,
    *,
    cursor: str | Unset = UNSET,
    sku: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["sku"] = sku

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/stores/{store_id}/products".format(
            store_id=quote(str(store_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ProductList | None:
    if response.status_code == 200:
        response_200 = ProductList.from_dict(response.json())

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
) -> Response[ErrorResponse | ProductList]:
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
    sku: str | Unset = UNSET,
) -> Response[ErrorResponse | ProductList]:
    """List a store's dishes

     The dishes of the restaurant this store sells from, newest first,
    keyset-paginated, each one as THIS store's branch sees it and as the
    restaurant's menu holds it. `name`, `description` and `price_cents` are
    what this branch sells the dish as; `menu` holds the menu's own values, so
    a branch's own name or price is never mistaken for the menu's.
    `current_price_cents` is what a customer pays today, with a running sale
    applied. `stock` is the count of units Listo may still sell here, `null`
    when the dish is not counted; `0` is sold out.

    `?sku=` narrows the list to the dish with that sku (compared ignoring
    upper and lower case). Reading needs no permission beyond a key that can
    see the store: it works on a restaurant that has not turned on menu edits.

    A restaurant that does not have the menu feature answers `404 not_found`.

    Args:
        store_id (str):
        cursor (str | Unset):
        sku (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProductList]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        cursor=cursor,
        sku=sku,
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
    sku: str | Unset = UNSET,
) -> ErrorResponse | ProductList | None:
    """List a store's dishes

     The dishes of the restaurant this store sells from, newest first,
    keyset-paginated, each one as THIS store's branch sees it and as the
    restaurant's menu holds it. `name`, `description` and `price_cents` are
    what this branch sells the dish as; `menu` holds the menu's own values, so
    a branch's own name or price is never mistaken for the menu's.
    `current_price_cents` is what a customer pays today, with a running sale
    applied. `stock` is the count of units Listo may still sell here, `null`
    when the dish is not counted; `0` is sold out.

    `?sku=` narrows the list to the dish with that sku (compared ignoring
    upper and lower case). Reading needs no permission beyond a key that can
    see the store: it works on a restaurant that has not turned on menu edits.

    A restaurant that does not have the menu feature answers `404 not_found`.

    Args:
        store_id (str):
        cursor (str | Unset):
        sku (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProductList
    """

    return sync_detailed(
        store_id=store_id,
        client=client,
        cursor=cursor,
        sku=sku,
    ).parsed


async def asyncio_detailed(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    sku: str | Unset = UNSET,
) -> Response[ErrorResponse | ProductList]:
    """List a store's dishes

     The dishes of the restaurant this store sells from, newest first,
    keyset-paginated, each one as THIS store's branch sees it and as the
    restaurant's menu holds it. `name`, `description` and `price_cents` are
    what this branch sells the dish as; `menu` holds the menu's own values, so
    a branch's own name or price is never mistaken for the menu's.
    `current_price_cents` is what a customer pays today, with a running sale
    applied. `stock` is the count of units Listo may still sell here, `null`
    when the dish is not counted; `0` is sold out.

    `?sku=` narrows the list to the dish with that sku (compared ignoring
    upper and lower case). Reading needs no permission beyond a key that can
    see the store: it works on a restaurant that has not turned on menu edits.

    A restaurant that does not have the menu feature answers `404 not_found`.

    Args:
        store_id (str):
        cursor (str | Unset):
        sku (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ProductList]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        cursor=cursor,
        sku=sku,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    store_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    sku: str | Unset = UNSET,
) -> ErrorResponse | ProductList | None:
    """List a store's dishes

     The dishes of the restaurant this store sells from, newest first,
    keyset-paginated, each one as THIS store's branch sees it and as the
    restaurant's menu holds it. `name`, `description` and `price_cents` are
    what this branch sells the dish as; `menu` holds the menu's own values, so
    a branch's own name or price is never mistaken for the menu's.
    `current_price_cents` is what a customer pays today, with a running sale
    applied. `stock` is the count of units Listo may still sell here, `null`
    when the dish is not counted; `0` is sold out.

    `?sku=` narrows the list to the dish with that sku (compared ignoring
    upper and lower case). Reading needs no permission beyond a key that can
    see the store: it works on a restaurant that has not turned on menu edits.

    A restaurant that does not have the menu feature answers `404 not_found`.

    Args:
        store_id (str):
        cursor (str | Unset):
        sku (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ProductList
    """

    return (
        await asyncio_detailed(
            store_id=store_id,
            client=client,
            cursor=cursor,
            sku=sku,
        )
    ).parsed
