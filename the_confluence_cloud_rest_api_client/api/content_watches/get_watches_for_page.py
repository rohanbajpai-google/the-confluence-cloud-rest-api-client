from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.watch_array import WatchArray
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
        "url": "/wiki/rest/api/content/{id}/notification/child-created".format(id=id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, WatchArray]]:
    if response.status_code == 200:
        response_200 = WatchArray.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, WatchArray]]:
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

) -> Response[Union[Any, WatchArray]]:
    """ Get watches for page

     Returns the watches for a page. A user that watches a page will receive
    receive notifications when the page is updated.

    If you want to manage watches for a page, use the following `user` methods:

    - [Get content watch status for user](#api-user-watch-content-contentId-get)
    - [Add content watch](#api-user-watch-content-contentId-post)
    - [Remove content watch](#api-user-watch-content-contentId-delete)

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
        Response[Union[Any, WatchArray]]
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

) -> Optional[Union[Any, WatchArray]]:
    """ Get watches for page

     Returns the watches for a page. A user that watches a page will receive
    receive notifications when the page is updated.

    If you want to manage watches for a page, use the following `user` methods:

    - [Get content watch status for user](#api-user-watch-content-contentId-get)
    - [Add content watch](#api-user-watch-content-contentId-post)
    - [Remove content watch](#api-user-watch-content-contentId-delete)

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
        Union[Any, WatchArray]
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

) -> Response[Union[Any, WatchArray]]:
    """ Get watches for page

     Returns the watches for a page. A user that watches a page will receive
    receive notifications when the page is updated.

    If you want to manage watches for a page, use the following `user` methods:

    - [Get content watch status for user](#api-user-watch-content-contentId-get)
    - [Add content watch](#api-user-watch-content-contentId-post)
    - [Remove content watch](#api-user-watch-content-contentId-delete)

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
        Response[Union[Any, WatchArray]]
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

) -> Optional[Union[Any, WatchArray]]:
    """ Get watches for page

     Returns the watches for a page. A user that watches a page will receive
    receive notifications when the page is updated.

    If you want to manage watches for a page, use the following `user` methods:

    - [Get content watch status for user](#api-user-watch-content-contentId-get)
    - [Add content watch](#api-user-watch-content-contentId-post)
    - [Remove content watch](#api-user-watch-content-contentId-delete)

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
        Union[Any, WatchArray]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
start=start,
limit=limit,

    )).parsed
