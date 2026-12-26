from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delivery import Delivery
from ...models.error_response import ErrorResponse
from ...models.retry_delivery_request import RetryDeliveryRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    delivery_id: str,
    *,
    body: RetryDeliveryRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/deliveries/{delivery_id}/retries".format(
            delivery_id=quote(str(delivery_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Delivery | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Delivery.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Delivery | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    delivery_id: str,
    *,
    client: AuthenticatedClient,
    body: RetryDeliveryRequest | Unset = UNSET,
) -> Response[Delivery | ErrorResponse]:
    """Retry a failed dispatch

     Re-dispatches a delivery that ended at `no_courier`. It is a fresh
    dispatch that keeps the delivery's `fee_cents`: the store's share of it
    is debited again, and a different courier booking price shows as a
    `requote_adjustment` ledger line (never for a delivery charged
    [a fixed price per delivery](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-
    has-its-own-delivery-rate)).
    The delivery id and your `external_id` are stable across retries: it
    stays the same order.

    A retry is a new dispatch, so it asks the store's Plan Listo again: a
    live store whose plan is not paid up is refused with `402
    plan_required` (unless Listo granted your account live trial
    deliveries and the store has never had a paid plan and is still waiting
    for its first charge, in which case it requests couriers until they
    are used), exactly as the
    create is.

    A retry charges again what the failed attempt gave back, as one debit
    on the balance that pays for the store's deliveries: the store's share
    of the fee, the order protection when the order paid it from the
    balance, the courier incentive of the new attempt (`incentive_cents`,
    which the body may change) and the delivery's customer tip
    (`tip_cents`, which stays with the delivery and cannot be changed),
    plus `tip_iva_cents`: the 16% IVA on those two amounts only, because
    the order protection already includes its own IVA. The debit is
    `business_fee_cents + order_protection_cents + incentive_cents +
    tip_cents + tip_iva_cents` when the delivery's
    `order_protection_paid_from` is `balance`, and `business_fee_cents +
    incentive_cents + tip_cents + tip_iva_cents` when it is
    `card_payment`: that order protection came out of the customer's card
    payment and was never taken from the balance, so a retry does not
    charge it. Read the delivery's own `order_protection_paid_from`, never
    its `payment_method`: a `card` delivery booked before release 1.64.0
    (or created from an order placed before it) has its order protection
    taken from the balance and a retry charges it again. A balance that
    cannot cover the sum refuses the retry with `402
    insufficient_balance`, and the delivery stays at `no_courier`.

    A retry the courier network refuses for its distance, at the very edge
    of the store's 15 km service area, answers `422 out_of_service_area`,
    the code the quote and the create give the same fact. It is final: the
    delivery stays at `no_courier`, the attempt is recorded, and nothing is
    charged.

    While the courier network is closed in the store's area, a retry is
    refused with `409 courier_network_closed` and the delivery stays at
    `no_courier`. `error.message` names the closure and the reopening, as
    an ISO 8601 instant in the store's own time zone. It is not
    `retryable`: the identical request fails until the network reopens, so
    retry at that time. There is no `Retry-After` header on it, and nothing
    is charged.

    Args:
        delivery_id (str):
        body (RetryDeliveryRequest | Unset): Optional. Send a body only to change the courier
            incentive of the new attempt. The customer's tip (`tip_cents`) stays with the delivery and
            cannot be changed on a retry; a body that names it is refused with `422
            validation_failed`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | ErrorResponse]
    """

    kwargs = _get_kwargs(
        delivery_id=delivery_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    delivery_id: str,
    *,
    client: AuthenticatedClient,
    body: RetryDeliveryRequest | Unset = UNSET,
) -> Delivery | ErrorResponse | None:
    """Retry a failed dispatch

     Re-dispatches a delivery that ended at `no_courier`. It is a fresh
    dispatch that keeps the delivery's `fee_cents`: the store's share of it
    is debited again, and a different courier booking price shows as a
    `requote_adjustment` ledger line (never for a delivery charged
    [a fixed price per delivery](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-
    has-its-own-delivery-rate)).
    The delivery id and your `external_id` are stable across retries: it
    stays the same order.

    A retry is a new dispatch, so it asks the store's Plan Listo again: a
    live store whose plan is not paid up is refused with `402
    plan_required` (unless Listo granted your account live trial
    deliveries and the store has never had a paid plan and is still waiting
    for its first charge, in which case it requests couriers until they
    are used), exactly as the
    create is.

    A retry charges again what the failed attempt gave back, as one debit
    on the balance that pays for the store's deliveries: the store's share
    of the fee, the order protection when the order paid it from the
    balance, the courier incentive of the new attempt (`incentive_cents`,
    which the body may change) and the delivery's customer tip
    (`tip_cents`, which stays with the delivery and cannot be changed),
    plus `tip_iva_cents`: the 16% IVA on those two amounts only, because
    the order protection already includes its own IVA. The debit is
    `business_fee_cents + order_protection_cents + incentive_cents +
    tip_cents + tip_iva_cents` when the delivery's
    `order_protection_paid_from` is `balance`, and `business_fee_cents +
    incentive_cents + tip_cents + tip_iva_cents` when it is
    `card_payment`: that order protection came out of the customer's card
    payment and was never taken from the balance, so a retry does not
    charge it. Read the delivery's own `order_protection_paid_from`, never
    its `payment_method`: a `card` delivery booked before release 1.64.0
    (or created from an order placed before it) has its order protection
    taken from the balance and a retry charges it again. A balance that
    cannot cover the sum refuses the retry with `402
    insufficient_balance`, and the delivery stays at `no_courier`.

    A retry the courier network refuses for its distance, at the very edge
    of the store's 15 km service area, answers `422 out_of_service_area`,
    the code the quote and the create give the same fact. It is final: the
    delivery stays at `no_courier`, the attempt is recorded, and nothing is
    charged.

    While the courier network is closed in the store's area, a retry is
    refused with `409 courier_network_closed` and the delivery stays at
    `no_courier`. `error.message` names the closure and the reopening, as
    an ISO 8601 instant in the store's own time zone. It is not
    `retryable`: the identical request fails until the network reopens, so
    retry at that time. There is no `Retry-After` header on it, and nothing
    is charged.

    Args:
        delivery_id (str):
        body (RetryDeliveryRequest | Unset): Optional. Send a body only to change the courier
            incentive of the new attempt. The customer's tip (`tip_cents`) stays with the delivery and
            cannot be changed on a retry; a body that names it is refused with `422
            validation_failed`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | ErrorResponse
    """

    return sync_detailed(
        delivery_id=delivery_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    delivery_id: str,
    *,
    client: AuthenticatedClient,
    body: RetryDeliveryRequest | Unset = UNSET,
) -> Response[Delivery | ErrorResponse]:
    """Retry a failed dispatch

     Re-dispatches a delivery that ended at `no_courier`. It is a fresh
    dispatch that keeps the delivery's `fee_cents`: the store's share of it
    is debited again, and a different courier booking price shows as a
    `requote_adjustment` ledger line (never for a delivery charged
    [a fixed price per delivery](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-
    has-its-own-delivery-rate)).
    The delivery id and your `external_id` are stable across retries: it
    stays the same order.

    A retry is a new dispatch, so it asks the store's Plan Listo again: a
    live store whose plan is not paid up is refused with `402
    plan_required` (unless Listo granted your account live trial
    deliveries and the store has never had a paid plan and is still waiting
    for its first charge, in which case it requests couriers until they
    are used), exactly as the
    create is.

    A retry charges again what the failed attempt gave back, as one debit
    on the balance that pays for the store's deliveries: the store's share
    of the fee, the order protection when the order paid it from the
    balance, the courier incentive of the new attempt (`incentive_cents`,
    which the body may change) and the delivery's customer tip
    (`tip_cents`, which stays with the delivery and cannot be changed),
    plus `tip_iva_cents`: the 16% IVA on those two amounts only, because
    the order protection already includes its own IVA. The debit is
    `business_fee_cents + order_protection_cents + incentive_cents +
    tip_cents + tip_iva_cents` when the delivery's
    `order_protection_paid_from` is `balance`, and `business_fee_cents +
    incentive_cents + tip_cents + tip_iva_cents` when it is
    `card_payment`: that order protection came out of the customer's card
    payment and was never taken from the balance, so a retry does not
    charge it. Read the delivery's own `order_protection_paid_from`, never
    its `payment_method`: a `card` delivery booked before release 1.64.0
    (or created from an order placed before it) has its order protection
    taken from the balance and a retry charges it again. A balance that
    cannot cover the sum refuses the retry with `402
    insufficient_balance`, and the delivery stays at `no_courier`.

    A retry the courier network refuses for its distance, at the very edge
    of the store's 15 km service area, answers `422 out_of_service_area`,
    the code the quote and the create give the same fact. It is final: the
    delivery stays at `no_courier`, the attempt is recorded, and nothing is
    charged.

    While the courier network is closed in the store's area, a retry is
    refused with `409 courier_network_closed` and the delivery stays at
    `no_courier`. `error.message` names the closure and the reopening, as
    an ISO 8601 instant in the store's own time zone. It is not
    `retryable`: the identical request fails until the network reopens, so
    retry at that time. There is no `Retry-After` header on it, and nothing
    is charged.

    Args:
        delivery_id (str):
        body (RetryDeliveryRequest | Unset): Optional. Send a body only to change the courier
            incentive of the new attempt. The customer's tip (`tip_cents`) stays with the delivery and
            cannot be changed on a retry; a body that names it is refused with `422
            validation_failed`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery | ErrorResponse]
    """

    kwargs = _get_kwargs(
        delivery_id=delivery_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    delivery_id: str,
    *,
    client: AuthenticatedClient,
    body: RetryDeliveryRequest | Unset = UNSET,
) -> Delivery | ErrorResponse | None:
    """Retry a failed dispatch

     Re-dispatches a delivery that ended at `no_courier`. It is a fresh
    dispatch that keeps the delivery's `fee_cents`: the store's share of it
    is debited again, and a different courier booking price shows as a
    `requote_adjustment` ledger line (never for a delivery charged
    [a fixed price per delivery](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-
    has-its-own-delivery-rate)).
    The delivery id and your `external_id` are stable across retries: it
    stays the same order.

    A retry is a new dispatch, so it asks the store's Plan Listo again: a
    live store whose plan is not paid up is refused with `402
    plan_required` (unless Listo granted your account live trial
    deliveries and the store has never had a paid plan and is still waiting
    for its first charge, in which case it requests couriers until they
    are used), exactly as the
    create is.

    A retry charges again what the failed attempt gave back, as one debit
    on the balance that pays for the store's deliveries: the store's share
    of the fee, the order protection when the order paid it from the
    balance, the courier incentive of the new attempt (`incentive_cents`,
    which the body may change) and the delivery's customer tip
    (`tip_cents`, which stays with the delivery and cannot be changed),
    plus `tip_iva_cents`: the 16% IVA on those two amounts only, because
    the order protection already includes its own IVA. The debit is
    `business_fee_cents + order_protection_cents + incentive_cents +
    tip_cents + tip_iva_cents` when the delivery's
    `order_protection_paid_from` is `balance`, and `business_fee_cents +
    incentive_cents + tip_cents + tip_iva_cents` when it is
    `card_payment`: that order protection came out of the customer's card
    payment and was never taken from the balance, so a retry does not
    charge it. Read the delivery's own `order_protection_paid_from`, never
    its `payment_method`: a `card` delivery booked before release 1.64.0
    (or created from an order placed before it) has its order protection
    taken from the balance and a retry charges it again. A balance that
    cannot cover the sum refuses the retry with `402
    insufficient_balance`, and the delivery stays at `no_courier`.

    A retry the courier network refuses for its distance, at the very edge
    of the store's 15 km service area, answers `422 out_of_service_area`,
    the code the quote and the create give the same fact. It is final: the
    delivery stays at `no_courier`, the attempt is recorded, and nothing is
    charged.

    While the courier network is closed in the store's area, a retry is
    refused with `409 courier_network_closed` and the delivery stays at
    `no_courier`. `error.message` names the closure and the reopening, as
    an ISO 8601 instant in the store's own time zone. It is not
    `retryable`: the identical request fails until the network reopens, so
    retry at that time. There is no `Retry-After` header on it, and nothing
    is charged.

    Args:
        delivery_id (str):
        body (RetryDeliveryRequest | Unset): Optional. Send a body only to change the courier
            incentive of the new attempt. The customer's tip (`tip_cents`) stays with the delivery and
            cannot be changed on a retry; a body that names it is refused with `422
            validation_failed`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery | ErrorResponse
    """

    return (
        await asyncio_detailed(
            delivery_id=delivery_id,
            client=client,
            body=body,
        )
    ).parsed
