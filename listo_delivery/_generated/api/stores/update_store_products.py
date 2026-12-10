from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.menu_write_result import MenuWriteResult
from ...models.update_products_request import UpdateProductsRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    store_id: str,
    *,
    body: UpdateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/stores/{store_id}/product_updates".format(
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
    body: UpdateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | MenuWriteResult]:
    """Change dishes and stock

     Changes up to 500 existing dishes in one call. Name each dish by its `sku`
    or by its `id` (a dish created in the console may have no sku: name it by
    `id` and send a `sku` to give it one). Each item may change the price,
    the sale, the stock count, a pause, whether the dish is sold at this
    branch, and the dish's name, description and category.

    `stock` sets the count of units Listo may still sell at this branch, and
    `null` stops counting the dish. `stock_adjustment` adds (or, negative,
    subtracts) atomically and is refused if it would go below zero. Listo
    subtracts the units of its own orders from the count when an order is
    placed and gives them back to that same count if the order is canceled
    or rejected (a count that was cleared, or cleared and set again, since
    the order took its units gets nothing back), so when you send a full
    count while orders are arriving, send the count you last read as
    `expected_stock` beside `stock`: the item is refused with
    `stock_changed` (and `details.stock` holds the count now) when the
    stored count differs from it at the moment of the write. That is a
    check on the current count and never protection against a repeat: a
    count that went back to the same value is accepted. To repeat a call
    whose answer you lost, send the same body with the same
    `Idempotency-Key` within 24 hours, and send only the corrected item
    under a new key after a refused item.

    `pause` is `until_tomorrow` or `indefinite`, and `null` lifts a pause
    your key set earlier (it never lifts a pause the restaurant or its
    register set). A dish at `0` is sold out whether or not it is paused.

    At a restaurant that has only this branch, `price_cents` is the menu price
    and `sale` writes the dish's sale. At a branch of a restaurant that runs
    several, `price_cents` writes THIS branch's own price and moves no other
    branch (the menu price stays as it is, and sending the menu's own price
    removes the branch's), but only for a dish that already has a menu price:
    a dish with none is refused for that item with `validation_failed` (`param:
    price_cents`), so price it first through the store that is the restaurant's
    only branch, or in its console. `sale` is refused there with
    `sale_not_available_at_branch`. A dish whose price comes from an option
    group refuses both with `price_set_by_option_group`.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: a refused item is answered in its `error`
    and skipped (it leaves nothing behind: no field, no sku, no new section)
    and the others are applied; the refused item's request id is the
    `X-Request-Id` header of this response. An item that names neither `id`
    nor `sku` is such a refused item (`validation_failed`, `param: id`), not a
    `422` of the whole call. The request-level checks, permissions and
    register rules are those of `POST /v1/stores/{store_id}/products`
    (including `403`, `404`, `409`, `422` and the `429` throttle with
    `Retry-After`), except that a restaurant whose register would overwrite
    price, sale, name, description and category refuses those fields item by
    item with `menu_managed_by_register` and accepts stock, pauses and
    `sold_here`.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (UpdateProductsRequest): The changes to make, 1 to 500.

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
    body: UpdateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | MenuWriteResult | None:
    """Change dishes and stock

     Changes up to 500 existing dishes in one call. Name each dish by its `sku`
    or by its `id` (a dish created in the console may have no sku: name it by
    `id` and send a `sku` to give it one). Each item may change the price,
    the sale, the stock count, a pause, whether the dish is sold at this
    branch, and the dish's name, description and category.

    `stock` sets the count of units Listo may still sell at this branch, and
    `null` stops counting the dish. `stock_adjustment` adds (or, negative,
    subtracts) atomically and is refused if it would go below zero. Listo
    subtracts the units of its own orders from the count when an order is
    placed and gives them back to that same count if the order is canceled
    or rejected (a count that was cleared, or cleared and set again, since
    the order took its units gets nothing back), so when you send a full
    count while orders are arriving, send the count you last read as
    `expected_stock` beside `stock`: the item is refused with
    `stock_changed` (and `details.stock` holds the count now) when the
    stored count differs from it at the moment of the write. That is a
    check on the current count and never protection against a repeat: a
    count that went back to the same value is accepted. To repeat a call
    whose answer you lost, send the same body with the same
    `Idempotency-Key` within 24 hours, and send only the corrected item
    under a new key after a refused item.

    `pause` is `until_tomorrow` or `indefinite`, and `null` lifts a pause
    your key set earlier (it never lifts a pause the restaurant or its
    register set). A dish at `0` is sold out whether or not it is paused.

    At a restaurant that has only this branch, `price_cents` is the menu price
    and `sale` writes the dish's sale. At a branch of a restaurant that runs
    several, `price_cents` writes THIS branch's own price and moves no other
    branch (the menu price stays as it is, and sending the menu's own price
    removes the branch's), but only for a dish that already has a menu price:
    a dish with none is refused for that item with `validation_failed` (`param:
    price_cents`), so price it first through the store that is the restaurant's
    only branch, or in its console. `sale` is refused there with
    `sale_not_available_at_branch`. A dish whose price comes from an option
    group refuses both with `price_set_by_option_group`.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: a refused item is answered in its `error`
    and skipped (it leaves nothing behind: no field, no sku, no new section)
    and the others are applied; the refused item's request id is the
    `X-Request-Id` header of this response. An item that names neither `id`
    nor `sku` is such a refused item (`validation_failed`, `param: id`), not a
    `422` of the whole call. The request-level checks, permissions and
    register rules are those of `POST /v1/stores/{store_id}/products`
    (including `403`, `404`, `409`, `422` and the `429` throttle with
    `Retry-After`), except that a restaurant whose register would overwrite
    price, sale, name, description and category refuses those fields item by
    item with `menu_managed_by_register` and accepts stock, pauses and
    `sold_here`.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (UpdateProductsRequest): The changes to make, 1 to 500.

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
    body: UpdateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | MenuWriteResult]:
    """Change dishes and stock

     Changes up to 500 existing dishes in one call. Name each dish by its `sku`
    or by its `id` (a dish created in the console may have no sku: name it by
    `id` and send a `sku` to give it one). Each item may change the price,
    the sale, the stock count, a pause, whether the dish is sold at this
    branch, and the dish's name, description and category.

    `stock` sets the count of units Listo may still sell at this branch, and
    `null` stops counting the dish. `stock_adjustment` adds (or, negative,
    subtracts) atomically and is refused if it would go below zero. Listo
    subtracts the units of its own orders from the count when an order is
    placed and gives them back to that same count if the order is canceled
    or rejected (a count that was cleared, or cleared and set again, since
    the order took its units gets nothing back), so when you send a full
    count while orders are arriving, send the count you last read as
    `expected_stock` beside `stock`: the item is refused with
    `stock_changed` (and `details.stock` holds the count now) when the
    stored count differs from it at the moment of the write. That is a
    check on the current count and never protection against a repeat: a
    count that went back to the same value is accepted. To repeat a call
    whose answer you lost, send the same body with the same
    `Idempotency-Key` within 24 hours, and send only the corrected item
    under a new key after a refused item.

    `pause` is `until_tomorrow` or `indefinite`, and `null` lifts a pause
    your key set earlier (it never lifts a pause the restaurant or its
    register set). A dish at `0` is sold out whether or not it is paused.

    At a restaurant that has only this branch, `price_cents` is the menu price
    and `sale` writes the dish's sale. At a branch of a restaurant that runs
    several, `price_cents` writes THIS branch's own price and moves no other
    branch (the menu price stays as it is, and sending the menu's own price
    removes the branch's), but only for a dish that already has a menu price:
    a dish with none is refused for that item with `validation_failed` (`param:
    price_cents`), so price it first through the store that is the restaurant's
    only branch, or in its console. `sale` is refused there with
    `sale_not_available_at_branch`. A dish whose price comes from an option
    group refuses both with `price_set_by_option_group`.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: a refused item is answered in its `error`
    and skipped (it leaves nothing behind: no field, no sku, no new section)
    and the others are applied; the refused item's request id is the
    `X-Request-Id` header of this response. An item that names neither `id`
    nor `sku` is such a refused item (`validation_failed`, `param: id`), not a
    `422` of the whole call. The request-level checks, permissions and
    register rules are those of `POST /v1/stores/{store_id}/products`
    (including `403`, `404`, `409`, `422` and the `429` throttle with
    `Retry-After`), except that a restaurant whose register would overwrite
    price, sale, name, description and category refuses those fields item by
    item with `menu_managed_by_register` and accepts stock, pauses and
    `sold_here`.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (UpdateProductsRequest): The changes to make, 1 to 500.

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
    body: UpdateProductsRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | MenuWriteResult | None:
    """Change dishes and stock

     Changes up to 500 existing dishes in one call. Name each dish by its `sku`
    or by its `id` (a dish created in the console may have no sku: name it by
    `id` and send a `sku` to give it one). Each item may change the price,
    the sale, the stock count, a pause, whether the dish is sold at this
    branch, and the dish's name, description and category.

    `stock` sets the count of units Listo may still sell at this branch, and
    `null` stops counting the dish. `stock_adjustment` adds (or, negative,
    subtracts) atomically and is refused if it would go below zero. Listo
    subtracts the units of its own orders from the count when an order is
    placed and gives them back to that same count if the order is canceled
    or rejected (a count that was cleared, or cleared and set again, since
    the order took its units gets nothing back), so when you send a full
    count while orders are arriving, send the count you last read as
    `expected_stock` beside `stock`: the item is refused with
    `stock_changed` (and `details.stock` holds the count now) when the
    stored count differs from it at the moment of the write. That is a
    check on the current count and never protection against a repeat: a
    count that went back to the same value is accepted. To repeat a call
    whose answer you lost, send the same body with the same
    `Idempotency-Key` within 24 hours, and send only the corrected item
    under a new key after a refused item.

    `pause` is `until_tomorrow` or `indefinite`, and `null` lifts a pause
    your key set earlier (it never lifts a pause the restaurant or its
    register set). A dish at `0` is sold out whether or not it is paused.

    At a restaurant that has only this branch, `price_cents` is the menu price
    and `sale` writes the dish's sale. At a branch of a restaurant that runs
    several, `price_cents` writes THIS branch's own price and moves no other
    branch (the menu price stays as it is, and sending the menu's own price
    removes the branch's), but only for a dish that already has a menu price:
    a dish with none is refused for that item with `validation_failed` (`param:
    price_cents`), so price it first through the store that is the restaurant's
    only branch, or in its console. `sale` is refused there with
    `sale_not_available_at_branch`. A dish whose price comes from an option
    group refuses both with `price_set_by_option_group`.

    A call that passes the request-level checks answers `200` with a
    `results` list, one entry per item in the order you sent them, and the
    whole call is one transaction: a refused item is answered in its `error`
    and skipped (it leaves nothing behind: no field, no sku, no new section)
    and the others are applied; the refused item's request id is the
    `X-Request-Id` header of this response. An item that names neither `id`
    nor `sku` is such a refused item (`validation_failed`, `param: id`), not a
    `422` of the whole call. The request-level checks, permissions and
    register rules are those of `POST /v1/stores/{store_id}/products`
    (including `403`, `404`, `409`, `422` and the `429` throttle with
    `Retry-After`), except that a restaurant whose register would overwrite
    price, sale, name, description and category refuses those fields item by
    item with `menu_managed_by_register` and accepts stock, pauses and
    `sold_here`.

    Args:
        store_id (str):
        idempotency_key (str | Unset):
        body (UpdateProductsRequest): The changes to make, 1 to 500.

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
