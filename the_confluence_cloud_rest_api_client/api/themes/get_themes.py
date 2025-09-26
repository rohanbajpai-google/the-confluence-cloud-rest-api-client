from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.theme_array import ThemeArray
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 100,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/settings/theme",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[ThemeArray]:
    if response.status_code == 200:
        response_200 = ThemeArray.from_dict(response.json())



        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[ThemeArray]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 100,

) -> Response[ThemeArray]:
    """ Get themes

     Returns all themes, not including the default theme.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ThemeArray]
     """


    kwargs = _get_kwargs(
        start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 100,

) -> Optional[ThemeArray]:
    """ Get themes

     Returns all themes, not including the default theme.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ThemeArray
     """


    return sync_detailed(
        client=client,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 100,

) -> Response[ThemeArray]:
    """ Get themes

     Returns all themes, not including the default theme.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ThemeArray]
     """


    kwargs = _get_kwargs(
        start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 100,

) -> Optional[ThemeArray]:
    """ Get themes

     Returns all themes, not including the default theme.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ThemeArray
     """


    return (await asyncio_detailed(
        client=client,
start=start,
limit=limit,

    )).parsed
