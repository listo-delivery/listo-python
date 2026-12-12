from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.handoff import Handoff
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/handoffs/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Handoff | None:
    if response.status_code == 200:
        response_200 = Handoff.from_dict(response.json())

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
) -> Response[ErrorResponse | Handoff]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | Handoff]:
    """Get a handoff

     Fetches one hand-off by its `hof_` id: the customer, a summary of why
    the assistant stopped, the assistant's own reason when it gave one, the
    newest open order of the chat when it has one, and the console link of
    the chat. A hand-off that is not yours, that was opened in the other
    mode, or that began before its store joined your account is
    `404 not_found`.

    It is the same object the two hand-off events carry, read as it is now:
    `status` says whether the chat still needs a person, and `ended_at` and
    `ended_by` say when and how it stopped needing one. It changes nothing.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Handoff]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | Handoff | None:
    """Get a handoff

     Fetches one hand-off by its `hof_` id: the customer, a summary of why
    the assistant stopped, the assistant's own reason when it gave one, the
    newest open order of the chat when it has one, and the console link of
    the chat. A hand-off that is not yours, that was opened in the other
    mode, or that began before its store joined your account is
    `404 not_found`.

    It is the same object the two hand-off events carry, read as it is now:
    `status` says whether the chat still needs a person, and `ended_at` and
    `ended_by` say when and how it stopped needing one. It changes nothing.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Handoff
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | Handoff]:
    """Get a handoff

     Fetches one hand-off by its `hof_` id: the customer, a summary of why
    the assistant stopped, the assistant's own reason when it gave one, the
    newest open order of the chat when it has one, and the console link of
    the chat. A hand-off that is not yours, that was opened in the other
    mode, or that began before its store joined your account is
    `404 not_found`.

    It is the same object the two hand-off events carry, read as it is now:
    `status` says whether the chat still needs a person, and `ended_at` and
    `ended_by` say when and how it stopped needing one. It changes nothing.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Handoff]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | Handoff | None:
    """Get a handoff

     Fetches one hand-off by its `hof_` id: the customer, a summary of why
    the assistant stopped, the assistant's own reason when it gave one, the
    newest open order of the chat when it has one, and the console link of
    the chat. A hand-off that is not yours, that was opened in the other
    mode, or that began before its store joined your account is
    `404 not_found`.

    It is the same object the two hand-off events carry, read as it is now:
    `status` says whether the chat still needs a person, and `ended_at` and
    `ended_by` say when and how it stopped needing one. It changes nothing.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Handoff
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
