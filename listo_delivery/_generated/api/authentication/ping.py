from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.ping import Ping
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/ping",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | Ping | None:
    if response.status_code == 200:
        response_200 = Ping.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | Ping]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | Ping]:
    """Check that your API key works

     Confirms that a key is valid and tells you which world it acts in.
    Build against this first: it exercises authentication, rate limiting
    (per partner and per mode, with the budget in the `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset` headers) and the error
    envelope without creating anything.

    A read-only key can call this and every other `GET`. Any call that
    creates, changes or cancels something with a read-only key is refused
    with `403 read_only_key`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Ping]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | Ping | None:
    """Check that your API key works

     Confirms that a key is valid and tells you which world it acts in.
    Build against this first: it exercises authentication, rate limiting
    (per partner and per mode, with the budget in the `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset` headers) and the error
    envelope without creating anything.

    A read-only key can call this and every other `GET`. Any call that
    creates, changes or cancels something with a read-only key is refused
    with `403 read_only_key`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Ping
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | Ping]:
    """Check that your API key works

     Confirms that a key is valid and tells you which world it acts in.
    Build against this first: it exercises authentication, rate limiting
    (per partner and per mode, with the budget in the `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset` headers) and the error
    envelope without creating anything.

    A read-only key can call this and every other `GET`. Any call that
    creates, changes or cancels something with a read-only key is refused
    with `403 read_only_key`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Ping]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | Ping | None:
    """Check that your API key works

     Confirms that a key is valid and tells you which world it acts in.
    Build against this first: it exercises authentication, rate limiting
    (per partner and per mode, with the budget in the `x-ratelimit-limit`,
    `x-ratelimit-remaining` and `x-ratelimit-reset` headers) and the error
    envelope without creating anything.

    A read-only key can call this and every other `GET`. Any call that
    creates, changes or cancels something with a read-only key is refused
    with `403 read_only_key`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Ping
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
