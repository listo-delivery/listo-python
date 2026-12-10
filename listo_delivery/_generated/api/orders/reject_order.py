from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.order import Order
from ...models.reject_order_request import RejectOrderRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_id: str,
    *,
    body: RejectOrderRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/orders/{order_id}/rejection".format(
            order_id=quote(str(order_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Order | None:
    if response.status_code == 200:
        response_200 = Order.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | Order]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: RejectOrderRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | Order]:
    """Reject an order

     Turns down an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a card payment is given back, and the order comes
    back `rejected`, with the reason in `rejection_reason`.

    `reason` is one of the reasons the restaurant can pick on its screen:
    `out_of_stock`, `saturated`, `closed` and `other`. `other` needs a
    `note`, the restaurant's own words, which the customer reads; no other
    reason takes one. `out_of_stock` needs `out_of_stock_lines`, the `id`
    of each line that ran out (the `id` of an element of the order's
    `lines`). A dish the store counts (`stock` on the dish is a number)
    is set to `0` and stays sold out until somebody restocks it: opening
    the store does not bring it back. A dish the store does not count is
    taken off the menu at that store until it next opens. Naming a line by
    its `id` means the same line however the order changed after you read
    it. A line that is not on this order is
    `422 validation_failed` naming `out_of_stock_lines`.

    `unanswered` is not a reason you can send: it is what an order nobody
    answered in time carries. Answering an order that is no longer waiting
    is `409 order_not_pending`, and `error.details.status` is the status it
    is in now.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (RejectOrderRequest): Why the order is turned down.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Order]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: RejectOrderRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | Order | None:
    """Reject an order

     Turns down an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a card payment is given back, and the order comes
    back `rejected`, with the reason in `rejection_reason`.

    `reason` is one of the reasons the restaurant can pick on its screen:
    `out_of_stock`, `saturated`, `closed` and `other`. `other` needs a
    `note`, the restaurant's own words, which the customer reads; no other
    reason takes one. `out_of_stock` needs `out_of_stock_lines`, the `id`
    of each line that ran out (the `id` of an element of the order's
    `lines`). A dish the store counts (`stock` on the dish is a number)
    is set to `0` and stays sold out until somebody restocks it: opening
    the store does not bring it back. A dish the store does not count is
    taken off the menu at that store until it next opens. Naming a line by
    its `id` means the same line however the order changed after you read
    it. A line that is not on this order is
    `422 validation_failed` naming `out_of_stock_lines`.

    `unanswered` is not a reason you can send: it is what an order nobody
    answered in time carries. Answering an order that is no longer waiting
    is `409 order_not_pending`, and `error.details.status` is the status it
    is in now.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (RejectOrderRequest): Why the order is turned down.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Order
    """

    return sync_detailed(
        order_id=order_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: RejectOrderRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | Order]:
    """Reject an order

     Turns down an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a card payment is given back, and the order comes
    back `rejected`, with the reason in `rejection_reason`.

    `reason` is one of the reasons the restaurant can pick on its screen:
    `out_of_stock`, `saturated`, `closed` and `other`. `other` needs a
    `note`, the restaurant's own words, which the customer reads; no other
    reason takes one. `out_of_stock` needs `out_of_stock_lines`, the `id`
    of each line that ran out (the `id` of an element of the order's
    `lines`). A dish the store counts (`stock` on the dish is a number)
    is set to `0` and stays sold out until somebody restocks it: opening
    the store does not bring it back. A dish the store does not count is
    taken off the menu at that store until it next opens. Naming a line by
    its `id` means the same line however the order changed after you read
    it. A line that is not on this order is
    `422 validation_failed` naming `out_of_stock_lines`.

    `unanswered` is not a reason you can send: it is what an order nobody
    answered in time carries. Answering an order that is no longer waiting
    is `409 order_not_pending`, and `error.details.status` is the status it
    is in now.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (RejectOrderRequest): Why the order is turned down.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Order]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: RejectOrderRequest,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | Order | None:
    """Reject an order

     Turns down an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a card payment is given back, and the order comes
    back `rejected`, with the reason in `rejection_reason`.

    `reason` is one of the reasons the restaurant can pick on its screen:
    `out_of_stock`, `saturated`, `closed` and `other`. `other` needs a
    `note`, the restaurant's own words, which the customer reads; no other
    reason takes one. `out_of_stock` needs `out_of_stock_lines`, the `id`
    of each line that ran out (the `id` of an element of the order's
    `lines`). A dish the store counts (`stock` on the dish is a number)
    is set to `0` and stays sold out until somebody restocks it: opening
    the store does not bring it back. A dish the store does not count is
    taken off the menu at that store until it next opens. Naming a line by
    its `id` means the same line however the order changed after you read
    it. A line that is not on this order is
    `422 validation_failed` naming `out_of_stock_lines`.

    `unanswered` is not a reason you can send: it is what an order nobody
    answered in time carries. Answering an order that is no longer waiting
    is `409 order_not_pending`, and `error.details.status` is the status it
    is in now.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (RejectOrderRequest): Why the order is turned down.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Order
    """

    return (
        await asyncio_detailed(
            order_id=order_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
