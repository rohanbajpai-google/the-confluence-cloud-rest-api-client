from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.space_watch_array import SpaceWatchArray
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    space_key: str,
    *,
    start: Union[Unset, str] = UNSET,
    limit: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/space/{space_key}/watch".format(space_key=space_key,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, SpaceWatchArray]]:
    if response.status_code == 200:
        response_200 = SpaceWatchArray.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, SpaceWatchArray]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, str] = UNSET,
    limit: Union[Unset, str] = UNSET,

) -> Response[Union[Any, SpaceWatchArray]]:
    """ Get space watchers

     Returns a list of watchers of a space

    Args:
        space_key (str):
        start (Union[Unset, str]):
        limit (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpaceWatchArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    space_key: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, str] = UNSET,
    limit: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, SpaceWatchArray]]:
    """ Get space watchers

     Returns a list of watchers of a space

    Args:
        space_key (str):
        start (Union[Unset, str]):
        limit (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpaceWatchArray]
     """


    return sync_detailed(
        space_key=space_key,
client=client,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, str] = UNSET,
    limit: Union[Unset, str] = UNSET,

) -> Response[Union[Any, SpaceWatchArray]]:
    """ Get space watchers

     Returns a list of watchers of a space

    Args:
        space_key (str):
        start (Union[Unset, str]):
        limit (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpaceWatchArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    space_key: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, str] = UNSET,
    limit: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, SpaceWatchArray]]:
    """ Get space watchers

     Returns a list of watchers of a space

    Args:
        space_key (str):
        start (Union[Unset, str]):
        limit (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpaceWatchArray]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,
start=start,
limit=limit,

    )).parsed
