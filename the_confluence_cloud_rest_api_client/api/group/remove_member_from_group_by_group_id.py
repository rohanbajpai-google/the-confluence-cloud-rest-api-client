from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset
from typing import Union



def _get_kwargs(
    *,
    group_id: str,
    account_id: str,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["groupId"] = group_id

    params["accountId"] = account_id

    params["key"] = key

    params["username"] = username


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/wiki/rest/api/group/userByGroupId",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 204:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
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
    *,
    client: AuthenticatedClient,
    group_id: str,
    account_id: str,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,

) -> Response[Any]:
    """ Remove member from group using group id

     Remove user as a member from a group.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    User must be a site admin.

    Args:
        group_id (str):
        account_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
account_id=account_id,
key=key,
username=username,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    group_id: str,
    account_id: str,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,

) -> Response[Any]:
    """ Remove member from group using group id

     Remove user as a member from a group.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    User must be a site admin.

    Args:
        group_id (str):
        account_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        group_id=group_id,
account_id=account_id,
key=key,
username=username,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

