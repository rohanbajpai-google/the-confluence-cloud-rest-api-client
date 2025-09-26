from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_group_members_by_group_id_expand_item import GetGroupMembersByGroupIdExpandItem
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    group_id: str,
    *,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,
    expand: Union[Unset, list[GetGroupMembersByGroupIdExpandItem]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["start"] = start

    params["limit"] = limit

    params["shouldReturnTotalSize"] = should_return_total_size

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item = expand_item_data.value
            json_expand.append(expand_item)


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/group/{group_id}/membersByGroupId".format(group_id=group_id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
        return None

    if response.status_code == 403:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,
    expand: Union[Unset, list[GetGroupMembersByGroupIdExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get group members

     Returns the users that are members of a group.

    Use updated Get group API

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        group_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.
        expand (Union[Unset, list[GetGroupMembersByGroupIdExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,
    should_return_total_size: Union[Unset, bool] = False,
    expand: Union[Unset, list[GetGroupMembersByGroupIdExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get group members

     Returns the users that are members of a group.

    Use updated Get group API

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        group_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.
        should_return_total_size (Union[Unset, bool]):  Default: False.
        expand (Union[Unset, list[GetGroupMembersByGroupIdExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
start=start,
limit=limit,
should_return_total_size=should_return_total_size,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

