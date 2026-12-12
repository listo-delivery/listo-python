from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.handoff_list import HandoffList
from ...models.list_handoffs_status import ListHandoffsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListHandoffsStatus | Unset = UNSET,
    store_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["store_id"] = store_id

    params["created_after"] = created_after

    params["created_before"] = created_before

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/handoffs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | HandoffList | None:
    if response.status_code == 200:
        response_200 = HandoffList.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | HandoffList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListHandoffsStatus | Unset = UNSET,
    store_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | HandoffList]:
    """List handoffs

     The hand-offs of the WhatsApp assistant at your stores, newest first,
    keyset-paginated the same way orders are. A hand-off is one time the
    assistant stopped in a customer's chat and handed it to a person at the
    restaurant. Filter by `status`, `store_id`, `created_after` and
    `created_before`.

    `status=open` lists the hand-offs whose chat still needs a person, so a
    system that restarts, or that missed a `conversation.handed_to_person`
    or `conversation.handoff_ended` event, reads it to rebuild what is
    waiting right now and clears anything else it shows. An ending it
    missed is not in that list: read it with `status=ended`, with the list
    unfiltered, or with `GET /v1/handoffs/{id}`. Any other `status` value
    matches nothing.

    The list is newest first by when the assistant stopped, and
    `created_after` and `created_before` compare that same instant. A key
    reads only the hand-offs opened in its own mode, so a test key does not
    see live ones, and a hand-off that began before its store joined your
    account is never listed. It changes nothing.

    Args:
        status (ListHandoffsStatus | Unset):
        store_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HandoffList]
    """

    kwargs = _get_kwargs(
        status=status,
        store_id=store_id,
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
    status: ListHandoffsStatus | Unset = UNSET,
    store_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | HandoffList | None:
    """List handoffs

     The hand-offs of the WhatsApp assistant at your stores, newest first,
    keyset-paginated the same way orders are. A hand-off is one time the
    assistant stopped in a customer's chat and handed it to a person at the
    restaurant. Filter by `status`, `store_id`, `created_after` and
    `created_before`.

    `status=open` lists the hand-offs whose chat still needs a person, so a
    system that restarts, or that missed a `conversation.handed_to_person`
    or `conversation.handoff_ended` event, reads it to rebuild what is
    waiting right now and clears anything else it shows. An ending it
    missed is not in that list: read it with `status=ended`, with the list
    unfiltered, or with `GET /v1/handoffs/{id}`. Any other `status` value
    matches nothing.

    The list is newest first by when the assistant stopped, and
    `created_after` and `created_before` compare that same instant. A key
    reads only the hand-offs opened in its own mode, so a test key does not
    see live ones, and a hand-off that began before its store joined your
    account is never listed. It changes nothing.

    Args:
        status (ListHandoffsStatus | Unset):
        store_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HandoffList
    """

    return sync_detailed(
        client=client,
        status=status,
        store_id=store_id,
        created_after=created_after,
        created_before=created_before,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListHandoffsStatus | Unset = UNSET,
    store_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ErrorResponse | HandoffList]:
    """List handoffs

     The hand-offs of the WhatsApp assistant at your stores, newest first,
    keyset-paginated the same way orders are. A hand-off is one time the
    assistant stopped in a customer's chat and handed it to a person at the
    restaurant. Filter by `status`, `store_id`, `created_after` and
    `created_before`.

    `status=open` lists the hand-offs whose chat still needs a person, so a
    system that restarts, or that missed a `conversation.handed_to_person`
    or `conversation.handoff_ended` event, reads it to rebuild what is
    waiting right now and clears anything else it shows. An ending it
    missed is not in that list: read it with `status=ended`, with the list
    unfiltered, or with `GET /v1/handoffs/{id}`. Any other `status` value
    matches nothing.

    The list is newest first by when the assistant stopped, and
    `created_after` and `created_before` compare that same instant. A key
    reads only the hand-offs opened in its own mode, so a test key does not
    see live ones, and a hand-off that began before its store joined your
    account is never listed. It changes nothing.

    Args:
        status (ListHandoffsStatus | Unset):
        store_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | HandoffList]
    """

    kwargs = _get_kwargs(
        status=status,
        store_id=store_id,
        created_after=created_after,
        created_before=created_before,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListHandoffsStatus | Unset = UNSET,
    store_id: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ErrorResponse | HandoffList | None:
    """List handoffs

     The hand-offs of the WhatsApp assistant at your stores, newest first,
    keyset-paginated the same way orders are. A hand-off is one time the
    assistant stopped in a customer's chat and handed it to a person at the
    restaurant. Filter by `status`, `store_id`, `created_after` and
    `created_before`.

    `status=open` lists the hand-offs whose chat still needs a person, so a
    system that restarts, or that missed a `conversation.handed_to_person`
    or `conversation.handoff_ended` event, reads it to rebuild what is
    waiting right now and clears anything else it shows. An ending it
    missed is not in that list: read it with `status=ended`, with the list
    unfiltered, or with `GET /v1/handoffs/{id}`. Any other `status` value
    matches nothing.

    The list is newest first by when the assistant stopped, and
    `created_after` and `created_before` compare that same instant. A key
    reads only the hand-offs opened in its own mode, so a test key does not
    see live ones, and a hand-off that began before its store joined your
    account is never listed. It changes nothing.

    Args:
        status (ListHandoffsStatus | Unset):
        store_id (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | HandoffList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            store_id=store_id,
            created_after=created_after,
            created_before=created_before,
            cursor=cursor,
        )
    ).parsed
