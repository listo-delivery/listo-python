from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_products_request import CreateProductsRequest
from ...models.error_response import ErrorResponse
from ...models.menu_write_result import MenuWriteResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    store_id: str,
    *,
    body: CreateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/stores/{store_id}/products".format(
            store_id=quote(str(store_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MenuWriteResult | None:
    if response.status_code == 200:
        response_200 = MenuWriteResult.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | MenuWriteResult]:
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
    body: CreateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | MenuWriteResult]:
    """Create dishes

     Creates up to 500 dishes in one call, at the restaurant this store
    belongs to. Each item needs a `sku` (so every dish you create can be found
    again), a `name`, a `category` (found by its name, ignoring accents and
    case, and created at the end of the menu when it does not exist) and a
    `price_cents`, which is always the MENU price. It may also start with a
    `stock` count, a `pause`, and `sold_here` false.

    At a restaurant that runs several branches, a new dish starts "not sold
    here" at every other branch, so one branch's new product is never on sale
    anywhere else until it is turned on there.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: an item that is refused (a sku the
    restaurant already holds, a value over a limit, an unknown field) is
    answered in its `error` and skipped, the other items are applied, and
    the refused item's request id is the `X-Request-Id` header of this
    response. The request-level checks answer without reading any item and
    write nothing: `401` for a key that is missing or revoked, `403
    read_only_key` for a read-only key, `404 not_found` when the store is not
    yours in this mode or its restaurant has no menu feature, `422
    validation_failed` for a body that is not a list of 1 to 500 objects,
    and `429 rate_limited` (with `Retry-After`) past 30 menu writes a minute
    for your account in that mode (the limit is per partner and per mode,
    shared by every key, OAuth connection and CLI token, and every response
    to a request with a recognised credential carries `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset`, for whichever of this
    call's limit and the overall limit has fewer requests left; a `401` carries
    none, and a `429` from an endpoint's own hourly cap carries only
    `Retry-After`).

    The store must be eligible for menu writes (`menu_editable` on the
    store), and each call still checks your key and the register:
    `403 menu_access_not_granted` when the restaurant connected to you and
    its owner has not allowed you to edit its menu, `409
    menu_account_not_exclusive` when its account also holds a venue that is
    not yours, and `409 menu_managed_by_register` when the branch's menu comes
    from its register or the restaurant's register would overwrite what you
    create.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (CreateProductsRequest): The dishes to create, 1 to 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MenuWriteResult]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    store_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | MenuWriteResult | None:
    """Create dishes

     Creates up to 500 dishes in one call, at the restaurant this store
    belongs to. Each item needs a `sku` (so every dish you create can be found
    again), a `name`, a `category` (found by its name, ignoring accents and
    case, and created at the end of the menu when it does not exist) and a
    `price_cents`, which is always the MENU price. It may also start with a
    `stock` count, a `pause`, and `sold_here` false.

    At a restaurant that runs several branches, a new dish starts "not sold
    here" at every other branch, so one branch's new product is never on sale
    anywhere else until it is turned on there.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: an item that is refused (a sku the
    restaurant already holds, a value over a limit, an unknown field) is
    answered in its `error` and skipped, the other items are applied, and
    the refused item's request id is the `X-Request-Id` header of this
    response. The request-level checks answer without reading any item and
    write nothing: `401` for a key that is missing or revoked, `403
    read_only_key` for a read-only key, `404 not_found` when the store is not
    yours in this mode or its restaurant has no menu feature, `422
    validation_failed` for a body that is not a list of 1 to 500 objects,
    and `429 rate_limited` (with `Retry-After`) past 30 menu writes a minute
    for your account in that mode (the limit is per partner and per mode,
    shared by every key, OAuth connection and CLI token, and every response
    to a request with a recognised credential carries `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset`, for whichever of this
    call's limit and the overall limit has fewer requests left; a `401` carries
    none, and a `429` from an endpoint's own hourly cap carries only
    `Retry-After`).

    The store must be eligible for menu writes (`menu_editable` on the
    store), and each call still checks your key and the register:
    `403 menu_access_not_granted` when the restaurant connected to you and
    its owner has not allowed you to edit its menu, `409
    menu_account_not_exclusive` when its account also holds a venue that is
    not yours, and `409 menu_managed_by_register` when the branch's menu comes
    from its register or the restaurant's register would overwrite what you
    create.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (CreateProductsRequest): The dishes to create, 1 to 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MenuWriteResult
    """

    return sync_detailed(
        store_id=store_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    store_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | MenuWriteResult]:
    """Create dishes

     Creates up to 500 dishes in one call, at the restaurant this store
    belongs to. Each item needs a `sku` (so every dish you create can be found
    again), a `name`, a `category` (found by its name, ignoring accents and
    case, and created at the end of the menu when it does not exist) and a
    `price_cents`, which is always the MENU price. It may also start with a
    `stock` count, a `pause`, and `sold_here` false.

    At a restaurant that runs several branches, a new dish starts "not sold
    here" at every other branch, so one branch's new product is never on sale
    anywhere else until it is turned on there.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: an item that is refused (a sku the
    restaurant already holds, a value over a limit, an unknown field) is
    answered in its `error` and skipped, the other items are applied, and
    the refused item's request id is the `X-Request-Id` header of this
    response. The request-level checks answer without reading any item and
    write nothing: `401` for a key that is missing or revoked, `403
    read_only_key` for a read-only key, `404 not_found` when the store is not
    yours in this mode or its restaurant has no menu feature, `422
    validation_failed` for a body that is not a list of 1 to 500 objects,
    and `429 rate_limited` (with `Retry-After`) past 30 menu writes a minute
    for your account in that mode (the limit is per partner and per mode,
    shared by every key, OAuth connection and CLI token, and every response
    to a request with a recognised credential carries `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset`, for whichever of this
    call's limit and the overall limit has fewer requests left; a `401` carries
    none, and a `429` from an endpoint's own hourly cap carries only
    `Retry-After`).

    The store must be eligible for menu writes (`menu_editable` on the
    store), and each call still checks your key and the register:
    `403 menu_access_not_granted` when the restaurant connected to you and
    its owner has not allowed you to edit its menu, `409
    menu_account_not_exclusive` when its account also holds a venue that is
    not yours, and `409 menu_managed_by_register` when the branch's menu comes
    from its register or the restaurant's register would overwrite what you
    create.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (CreateProductsRequest): The dishes to create, 1 to 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MenuWriteResult]
    """

    kwargs = _get_kwargs(
        store_id=store_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    store_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | MenuWriteResult | None:
    """Create dishes

     Creates up to 500 dishes in one call, at the restaurant this store
    belongs to. Each item needs a `sku` (so every dish you create can be found
    again), a `name`, a `category` (found by its name, ignoring accents and
    case, and created at the end of the menu when it does not exist) and a
    `price_cents`, which is always the MENU price. It may also start with a
    `stock` count, a `pause`, and `sold_here` false.

    At a restaurant that runs several branches, a new dish starts "not sold
    here" at every other branch, so one branch's new product is never on sale
    anywhere else until it is turned on there.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: an item that is refused (a sku the
    restaurant already holds, a value over a limit, an unknown field) is
    answered in its `error` and skipped, the other items are applied, and
    the refused item's request id is the `X-Request-Id` header of this
    response. The request-level checks answer without reading any item and
    write nothing: `401` for a key that is missing or revoked, `403
    read_only_key` for a read-only key, `404 not_found` when the store is not
    yours in this mode or its restaurant has no menu feature, `422
    validation_failed` for a body that is not a list of 1 to 500 objects,
    and `429 rate_limited` (with `Retry-After`) past 30 menu writes a minute
    for your account in that mode (the limit is per partner and per mode,
    shared by every key, OAuth connection and CLI token, and every response
    to a request with a recognised credential carries `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset`, for whichever of this
    call's limit and the overall limit has fewer requests left; a `401` carries
    none, and a `429` from an endpoint's own hourly cap carries only
    `Retry-After`).

    The store must be eligible for menu writes (`menu_editable` on the
    store), and each call still checks your key and the register:
    `403 menu_access_not_granted` when the restaurant connected to you and
    its owner has not allowed you to edit its menu, `409
    menu_account_not_exclusive` when its account also holds a venue that is
    not yours, and `409 menu_managed_by_register` when the branch's menu comes
    from its register or the restaurant's register would overwrite what you
    create.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (CreateProductsRequest): The dishes to create, 1 to 500.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MenuWriteResult
    """

    return (
        await asyncio_detailed(
            store_id=store_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
