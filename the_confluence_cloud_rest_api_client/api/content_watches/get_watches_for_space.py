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
    id: str,
    *,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/content/{id}/notification/created".format(id=id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, SpaceWatchArray]]:
    if response.status_code == 200:
        response_200 = SpaceWatchArray.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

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
    id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, SpaceWatchArray]]:
    """ Get watches for space

     Returns all space watches for the space that the content is in. A user that
    watches a space will receive receive notifications when any content in the
    space is updated.

    If you want to manage watches for a space, use the following `user` methods:

    - [Get space watch status for user](#api-user-watch-space-spaceKey-get)
    - [Add space watch](#api-user-watch-space-spaceKey-post)
    - [Remove space watch](#api-user-watch-space-spaceKey-delete)

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpaceWatchArray]]
     """


    kwargs = _get_kwargs(
        id=id,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, SpaceWatchArray]]:
    """ Get watches for space

     Returns all space watches for the space that the content is in. A user that
    watches a space will receive receive notifications when any content in the
    space is updated.

    If you want to manage watches for a space, use the following `user` methods:

    - [Get space watch status for user](#api-user-watch-space-spaceKey-get)
    - [Add space watch](#api-user-watch-space-spaceKey-post)
    - [Remove space watch](#api-user-watch-space-spaceKey-delete)

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpaceWatchArray]
     """


    return sync_detailed(
        id=id,
client=client,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, SpaceWatchArray]]:
    """ Get watches for space

     Returns all space watches for the space that the content is in. A user that
    watches a space will receive receive notifications when any content in the
    space is updated.

    If you want to manage watches for a space, use the following `user` methods:

    - [Get space watch status for user](#api-user-watch-space-spaceKey-get)
    - [Add space watch](#api-user-watch-space-spaceKey-post)
    - [Remove space watch](#api-user-watch-space-spaceKey-delete)

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpaceWatchArray]]
     """


    kwargs = _get_kwargs(
        id=id,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, SpaceWatchArray]]:
    """ Get watches for space

     Returns all space watches for the space that the content is in. A user that
    watches a space will receive receive notifications when any content in the
    space is updated.

    If you want to manage watches for a space, use the following `user` methods:

    - [Get space watch status for user](#api-user-watch-space-spaceKey-get)
    - [Add space watch](#api-user-watch-space-spaceKey-post)
    - [Remove space watch](#api-user-watch-space-spaceKey-delete)

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpaceWatchArray]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
start=start,
limit=limit,

    )).parsed
