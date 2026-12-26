from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accept_order_request import AcceptOrderRequest
from ...models.error_response import ErrorResponse
from ...models.order import Order
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_id: str,
    *,
    body: AcceptOrderRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/orders/{order_id}/acceptance".format(
            order_id=quote(str(order_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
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
    body: AcceptOrderRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | Order]:
    """Accept an order

     Accepts an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a delivery order gets its courier and your
    balance is debited the way a delivery you create is, and you get the
    order back, now `preparing` (or `ready`, when you say it is ready now).
    An accept the restaurant's screen would refuse is refused here with the
    same published codes: no balance for the courier (`402
    insufficient_balance`), a store that may not request couriers (`402
    plan_required`), an address no courier can reach (`422
    out_of_service_area`, `422 address_undeliverable`), no courier free
    right now (`409 no_couriers_available`, worth repeating unchanged after
    a few minutes), a pickup point still being confirmed (`409
    pickup_point_pending`) and a courier network that is closed in the
    store's area for the pickup time (`409 courier_network_closed`, whose
    message gives the reopening: a `ready_time` at or after it is accepted,
    and a counter pickup order is never refused for it). Nothing is created
    or charged when one of them answers. With [your own delivery
    rate](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-has-its-own-delivery-
    rate), an accept
    can also answer `422 out_of_service_area` (a longer route than it
    allows), `422 cash_over_cap` (no cash at the door) and,
    with a fixed price, `422 order_value_over_cap` (worth more than the order
    value its last price covers).

    Say when the food is ready with ONE of two fields. `prep_minutes` is
    one of the values the restaurant's screen offers for the order (0 means
    ready now; the usual set is 0, 10, 15, 25 and 40, plus the store's own
    usual time), and a value that is not offered is `422 validation_failed`
    naming `prep_minutes`, and the message lists the ones that are.
    `ready_time` is a time of day, `HH:MM` on the store's own clock, on the
    day the order is for. An order the customer asked for a later time keeps
    that time when you send neither.

    `four_wheel: true` sends the trip by car where a car is possible. A
    counter pickup order has no trip, so it ignores it.

    `request_dropoff_pincode: true` makes the courier ask the customer for
    the delivery code. Leave it out and the business's own setting decides,
    exactly as it does when the restaurant does not answer in time. `false`
    is refused (`422 validation_failed` naming `request_dropoff_pincode`):
    no code is switched off from here. An order worth more than $1,000
    always carries the code, whatever the setting is.

    The restaurant has 15 minutes to answer an order, and that does not
    change: an order nobody answered in time was rejected for it, and
    answering it is `409 order_not_pending`. That code is also what you
    get when anyone else answered the order first (the restaurant on its
    own screen, or another call of yours), and its `error.details.status`
    is the status the order is in now. Read it as where the order stands,
    never as proof that your own call is the one that answered it: to
    learn what a call whose answer you lost did, send an `Idempotency-Key`
    and repeat the same call.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (AcceptOrderRequest | Unset): How the order is accepted. Send `prep_minutes` or
            `ready_time` unless the
            customer asked for a later time and you keep it; every other field is
            optional.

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
    body: AcceptOrderRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | Order | None:
    """Accept an order

     Accepts an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a delivery order gets its courier and your
    balance is debited the way a delivery you create is, and you get the
    order back, now `preparing` (or `ready`, when you say it is ready now).
    An accept the restaurant's screen would refuse is refused here with the
    same published codes: no balance for the courier (`402
    insufficient_balance`), a store that may not request couriers (`402
    plan_required`), an address no courier can reach (`422
    out_of_service_area`, `422 address_undeliverable`), no courier free
    right now (`409 no_couriers_available`, worth repeating unchanged after
    a few minutes), a pickup point still being confirmed (`409
    pickup_point_pending`) and a courier network that is closed in the
    store's area for the pickup time (`409 courier_network_closed`, whose
    message gives the reopening: a `ready_time` at or after it is accepted,
    and a counter pickup order is never refused for it). Nothing is created
    or charged when one of them answers. With [your own delivery
    rate](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-has-its-own-delivery-
    rate), an accept
    can also answer `422 out_of_service_area` (a longer route than it
    allows), `422 cash_over_cap` (no cash at the door) and,
    with a fixed price, `422 order_value_over_cap` (worth more than the order
    value its last price covers).

    Say when the food is ready with ONE of two fields. `prep_minutes` is
    one of the values the restaurant's screen offers for the order (0 means
    ready now; the usual set is 0, 10, 15, 25 and 40, plus the store's own
    usual time), and a value that is not offered is `422 validation_failed`
    naming `prep_minutes`, and the message lists the ones that are.
    `ready_time` is a time of day, `HH:MM` on the store's own clock, on the
    day the order is for. An order the customer asked for a later time keeps
    that time when you send neither.

    `four_wheel: true` sends the trip by car where a car is possible. A
    counter pickup order has no trip, so it ignores it.

    `request_dropoff_pincode: true` makes the courier ask the customer for
    the delivery code. Leave it out and the business's own setting decides,
    exactly as it does when the restaurant does not answer in time. `false`
    is refused (`422 validation_failed` naming `request_dropoff_pincode`):
    no code is switched off from here. An order worth more than $1,000
    always carries the code, whatever the setting is.

    The restaurant has 15 minutes to answer an order, and that does not
    change: an order nobody answered in time was rejected for it, and
    answering it is `409 order_not_pending`. That code is also what you
    get when anyone else answered the order first (the restaurant on its
    own screen, or another call of yours), and its `error.details.status`
    is the status the order is in now. Read it as where the order stands,
    never as proof that your own call is the one that answered it: to
    learn what a call whose answer you lost did, send an `Idempotency-Key`
    and repeat the same call.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (AcceptOrderRequest | Unset): How the order is accepted. Send `prep_minutes` or
            `ready_time` unless the
            customer asked for a later time and you keep it; every other field is
            optional.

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
    body: AcceptOrderRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorResponse | Order]:
    """Accept an order

     Accepts an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a delivery order gets its courier and your
    balance is debited the way a delivery you create is, and you get the
    order back, now `preparing` (or `ready`, when you say it is ready now).
    An accept the restaurant's screen would refuse is refused here with the
    same published codes: no balance for the courier (`402
    insufficient_balance`), a store that may not request couriers (`402
    plan_required`), an address no courier can reach (`422
    out_of_service_area`, `422 address_undeliverable`), no courier free
    right now (`409 no_couriers_available`, worth repeating unchanged after
    a few minutes), a pickup point still being confirmed (`409
    pickup_point_pending`) and a courier network that is closed in the
    store's area for the pickup time (`409 courier_network_closed`, whose
    message gives the reopening: a `ready_time` at or after it is accepted,
    and a counter pickup order is never refused for it). Nothing is created
    or charged when one of them answers. With [your own delivery
    rate](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-has-its-own-delivery-
    rate), an accept
    can also answer `422 out_of_service_area` (a longer route than it
    allows), `422 cash_over_cap` (no cash at the door) and,
    with a fixed price, `422 order_value_over_cap` (worth more than the order
    value its last price covers).

    Say when the food is ready with ONE of two fields. `prep_minutes` is
    one of the values the restaurant's screen offers for the order (0 means
    ready now; the usual set is 0, 10, 15, 25 and 40, plus the store's own
    usual time), and a value that is not offered is `422 validation_failed`
    naming `prep_minutes`, and the message lists the ones that are.
    `ready_time` is a time of day, `HH:MM` on the store's own clock, on the
    day the order is for. An order the customer asked for a later time keeps
    that time when you send neither.

    `four_wheel: true` sends the trip by car where a car is possible. A
    counter pickup order has no trip, so it ignores it.

    `request_dropoff_pincode: true` makes the courier ask the customer for
    the delivery code. Leave it out and the business's own setting decides,
    exactly as it does when the restaurant does not answer in time. `false`
    is refused (`422 validation_failed` naming `request_dropoff_pincode`):
    no code is switched off from here. An order worth more than $1,000
    always carries the code, whatever the setting is.

    The restaurant has 15 minutes to answer an order, and that does not
    change: an order nobody answered in time was rejected for it, and
    answering it is `409 order_not_pending`. That code is also what you
    get when anyone else answered the order first (the restaurant on its
    own screen, or another call of yours), and its `error.details.status`
    is the status the order is in now. Read it as where the order stands,
    never as proof that your own call is the one that answered it: to
    learn what a call whose answer you lost did, send an `Idempotency-Key`
    and repeat the same call.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (AcceptOrderRequest | Unset): How the order is accepted. Send `prep_minutes` or
            `ready_time` unless the
            customer asked for a later time and you keep it; every other field is
            optional.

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
    body: AcceptOrderRequest | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ErrorResponse | Order | None:
    """Accept an order

     Accepts an order that is waiting for the restaurant's answer
    (`pending_confirmation`), exactly as the restaurant's own screen does:
    the customer is told, a delivery order gets its courier and your
    balance is debited the way a delivery you create is, and you get the
    order back, now `preparing` (or `ready`, when you say it is ready now).
    An accept the restaurant's screen would refuse is refused here with the
    same published codes: no balance for the courier (`402
    insufficient_balance`), a store that may not request couriers (`402
    plan_required`), an address no courier can reach (`422
    out_of_service_area`, `422 address_undeliverable`), no courier free
    right now (`409 no_couriers_available`, worth repeating unchanged after
    a few minutes), a pickup point still being confirmed (`409
    pickup_point_pending`) and a courier network that is closed in the
    store's area for the pickup time (`409 courier_network_closed`, whose
    message gives the reopening: a `ready_time` at or after it is accepted,
    and a counter pickup order is never refused for it). Nothing is created
    or charged when one of them answers. With [your own delivery
    rate](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-has-its-own-delivery-
    rate), an accept
    can also answer `422 out_of_service_area` (a longer route than it
    allows), `422 cash_over_cap` (no cash at the door) and,
    with a fixed price, `422 order_value_over_cap` (worth more than the order
    value its last price covers).

    Say when the food is ready with ONE of two fields. `prep_minutes` is
    one of the values the restaurant's screen offers for the order (0 means
    ready now; the usual set is 0, 10, 15, 25 and 40, plus the store's own
    usual time), and a value that is not offered is `422 validation_failed`
    naming `prep_minutes`, and the message lists the ones that are.
    `ready_time` is a time of day, `HH:MM` on the store's own clock, on the
    day the order is for. An order the customer asked for a later time keeps
    that time when you send neither.

    `four_wheel: true` sends the trip by car where a car is possible. A
    counter pickup order has no trip, so it ignores it.

    `request_dropoff_pincode: true` makes the courier ask the customer for
    the delivery code. Leave it out and the business's own setting decides,
    exactly as it does when the restaurant does not answer in time. `false`
    is refused (`422 validation_failed` naming `request_dropoff_pincode`):
    no code is switched off from here. An order worth more than $1,000
    always carries the code, whatever the setting is.

    The restaurant has 15 minutes to answer an order, and that does not
    change: an order nobody answered in time was rejected for it, and
    answering it is `409 order_not_pending`. That code is also what you
    get when anyone else answered the order first (the restaurant on its
    own screen, or another call of yours), and its `error.details.status`
    is the status the order is in now. Read it as where the order stands,
    never as proof that your own call is the one that answered it: to
    learn what a call whose answer you lost did, send an `Idempotency-Key`
    and repeat the same call.

    An `Idempotency-Key` header is optional. With one, repeating the same
    call returns the same JSON answer (the same status, fields and values)
    instead of running it again.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        body (AcceptOrderRequest | Unset): How the order is accepted. Send `prep_minutes` or
            `ready_time` unless the
            customer asked for a later time and you keep it; every other field is
            optional.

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
