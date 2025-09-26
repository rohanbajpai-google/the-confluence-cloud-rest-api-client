from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.group_array_with_links import GroupArrayWithLinks
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    query: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["query"] = query

    params["start"] = start

    params["limit"] = limit

    params["shouldReturnTotalSize"] = should_return_total_size


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/group/picker",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, GroupArrayWithLinks]]:
    if response.status_code == 200:
        response_200 = GroupArrayWithLinks.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, GroupArrayWithLinks]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,

) -> Response[Union[Any, GroupArrayWithLinks]]:
    """ Search groups by partial query

     Get search results of groups by partial query provided.

    Args:
        query (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GroupArrayWithLinks]]
     """


    kwargs = _get_kwargs(
        query=query,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    query: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,

) -> Optional[Union[Any, GroupArrayWithLinks]]:
    """ Search groups by partial query

     Get search results of groups by partial query provided.

    Args:
        query (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GroupArrayWithLinks]
     """


    return sync_detailed(
        client=client,
query=query,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,

) -> Response[Union[Any, GroupArrayWithLinks]]:
    """ Search groups by partial query

     Get search results of groups by partial query provided.

    Args:
        query (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GroupArrayWithLinks]]
     """


    kwargs = _get_kwargs(
        query=query,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    query: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,

) -> Optional[Union[Any, GroupArrayWithLinks]]:
    """ Search groups by partial query

     Get search results of groups by partial query provided.

    Args:
        query (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GroupArrayWithLinks]
     """


    return (await asyncio_detailed(
        client=client,
query=query,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,

    )).parsed
