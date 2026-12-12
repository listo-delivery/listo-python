from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.event_list import EventList
from ...models.list_events_type import ListEventsType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    type_: ListEventsType | Unset = UNSET,
    delivery_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    handoff_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["delivery_id"] = delivery_id

    params["order_id"] = order_id

    params["handoff_id"] = handoff_id

    params["created_after"] = created_after

    params["created_before"] = created_before

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | EventList | None:
    if response.status_code == 200:
        response_200 = EventList.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | EventList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    type_: ListEventsType | Unset = UNSET,
    delivery_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    handoff_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | EventList]:
    """List your webhook events

     The events Listo emitted for you, newest first, keyset-paginated. Each
    item is the webhook envelope exactly as your endpoint is sent it (`id`,
    `type`, `created_at`, `data`), whether or not your endpoint received it,
    so you can compare what you stored with what we meant to tell you. An
    event you asked for with `POST /v1/test_webhooks` is listed too and
    carries `test: true`.

    Filter by `type`, `delivery_id` (the events about one delivery),
    `order_id` (the events about one order), `handoff_id` (the events about
    one hand-off), `created_after` and `created_before`. `delivery.courier_location` is
    left out of an unfiltered list: it is emitted about every twenty seconds
    for every trip on the road and is never sent again, so it would bury
    everything else. Ask for it with `type=delivery.courier_location`.

    Whether an event reached your endpoint is a different question, answered
    by `GET /v1/webhook_deliveries`.

    Args:
        type_ (ListEventsType | Unset):
        delivery_id (str | Unset):
        order_id (str | Unset):
        handoff_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EventList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        delivery_id=delivery_id,
        order_id=order_id,
        handoff_id=handoff_id,
        created_after=created_after,
        created_before=created_before,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    type_: ListEventsType | Unset = UNSET,
    delivery_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    handoff_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | EventList | None:
    """List your webhook events

     The events Listo emitted for you, newest first, keyset-paginated. Each
    item is the webhook envelope exactly as your endpoint is sent it (`id`,
    `type`, `created_at`, `data`), whether or not your endpoint received it,
    so you can compare what you stored with what we meant to tell you. An
    event you asked for with `POST /v1/test_webhooks` is listed too and
    carries `test: true`.

    Filter by `type`, `delivery_id` (the events about one delivery),
    `order_id` (the events about one order), `handoff_id` (the events about
    one hand-off), `created_after` and `created_before`. `delivery.courier_location` is
    left out of an unfiltered list: it is emitted about every twenty seconds
    for every trip on the road and is never sent again, so it would bury
    everything else. Ask for it with `type=delivery.courier_location`.

    Whether an event reached your endpoint is a different question, answered
    by `GET /v1/webhook_deliveries`.

    Args:
        type_ (ListEventsType | Unset):
        delivery_id (str | Unset):
        order_id (str | Unset):
        handoff_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EventList
    """

    return sync_detailed(
        client=client,
        type_=type_,
        delivery_id=delivery_id,
        order_id=order_id,
        handoff_id=handoff_id,
        created_after=created_after,
        created_before=created_before,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    type_: ListEventsType | Unset = UNSET,
    delivery_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    handoff_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | EventList]:
    """List your webhook events

     The events Listo emitted for you, newest first, keyset-paginated. Each
    item is the webhook envelope exactly as your endpoint is sent it (`id`,
    `type`, `created_at`, `data`), whether or not your endpoint received it,
    so you can compare what you stored with what we meant to tell you. An
    event you asked for with `POST /v1/test_webhooks` is listed too and
    carries `test: true`.

    Filter by `type`, `delivery_id` (the events about one delivery),
    `order_id` (the events about one order), `handoff_id` (the events about
    one hand-off), `created_after` and `created_before`. `delivery.courier_location` is
    left out of an unfiltered list: it is emitted about every twenty seconds
    for every trip on the road and is never sent again, so it would bury
    everything else. Ask for it with `type=delivery.courier_location`.

    Whether an event reached your endpoint is a different question, answered
    by `GET /v1/webhook_deliveries`.

    Args:
        type_ (ListEventsType | Unset):
        delivery_id (str | Unset):
        order_id (str | Unset):
        handoff_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EventList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        delivery_id=delivery_id,
        order_id=order_id,
        handoff_id=handoff_id,
        created_after=created_after,
        created_before=created_before,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    type_: ListEventsType | Unset = UNSET,
    delivery_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    handoff_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | EventList | None:
    """List your webhook events

     The events Listo emitted for you, newest first, keyset-paginated. Each
    item is the webhook envelope exactly as your endpoint is sent it (`id`,
    `type`, `created_at`, `data`), whether or not your endpoint received it,
    so you can compare what you stored with what we meant to tell you. An
    event you asked for with `POST /v1/test_webhooks` is listed too and
    carries `test: true`.

    Filter by `type`, `delivery_id` (the events about one delivery),
    `order_id` (the events about one order), `handoff_id` (the events about
    one hand-off), `created_after` and `created_before`. `delivery.courier_location` is
    left out of an unfiltered list: it is emitted about every twenty seconds
    for every trip on the road and is never sent again, so it would bury
    everything else. Ask for it with `type=delivery.courier_location`.

    Whether an event reached your endpoint is a different question, answered
    by `GET /v1/webhook_deliveries`.

    Args:
        type_ (ListEventsType | Unset):
        delivery_id (str | Unset):
        order_id (str | Unset):
        handoff_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EventList
    """

    return (
        await asyncio_detailed(
            client=client,
            type_=type_,
            delivery_id=delivery_id,
            order_id=order_id,
            handoff_id=handoff_id,
            created_after=created_after,
            created_before=created_before,
            cursor=cursor,
        )
    ).parsed
