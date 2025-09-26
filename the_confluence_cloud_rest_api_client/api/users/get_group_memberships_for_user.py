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
    account_id: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["accountId"] = account_id

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/user/memberof",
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
    account_id: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, GroupArrayWithLinks]]:
    """ Get group memberships for user

     Returns the groups that a user is a member of.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GroupArrayWithLinks]]
     """


    kwargs = _get_kwargs(
        account_id=account_id,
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
    account_id: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, GroupArrayWithLinks]]:
    """ Get group memberships for user

     Returns the groups that a user is a member of.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GroupArrayWithLinks]
     """


    return sync_detailed(
        client=client,
account_id=account_id,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    account_id: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, GroupArrayWithLinks]]:
    """ Get group memberships for user

     Returns the groups that a user is a member of.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GroupArrayWithLinks]]
     """


    kwargs = _get_kwargs(
        account_id=account_id,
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
    account_id: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, GroupArrayWithLinks]]:
    """ Get group memberships for user

     Returns the groups that a user is a member of.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GroupArrayWithLinks]
     """


    return (await asyncio_detailed(
        client=client,
account_id=account_id,
start=start,
limit=limit,

    )).parsed
