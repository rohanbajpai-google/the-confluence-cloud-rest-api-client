from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset
from typing import Union



def _get_kwargs(
    id: str,
    operation_key: str,
    *,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["key"] = key

    params["username"] = username

    params["accountId"] = account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/content/{id}/restriction/byOperation/{operation_key}/user".format(id=id,operation_key=operation_key,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 200:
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
    id: str,
    operation_key: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Response[Any]:
    """ Get content restriction status for user

     Returns whether the specified content restriction applies to a user.
    For example, if a page with `id=123` has a `read` restriction for a user with an account ID of
    `384093:32b4d9w0-f6a5-3535-11a3-9c8c88d10192`, the following request will return `true`:

    `/wiki/rest/api/content/123/restriction/byOperation/read/user?accountId=384093:32b4d9w0-f6a5-3535-
    11a3-9c8c88d10192`

    Note that a response of `true` does not guarantee that the user can view the page, as it does not
    account for
    account-inherited restrictions, space permissions, or even product access. For more
    information, see [Confluence permissions](https://confluence.atlassian.com/x/_AozKw).

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content.

    Args:
        id (str):
        operation_key (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
operation_key=operation_key,
key=key,
username=username,
account_id=account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    operation_key: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Response[Any]:
    """ Get content restriction status for user

     Returns whether the specified content restriction applies to a user.
    For example, if a page with `id=123` has a `read` restriction for a user with an account ID of
    `384093:32b4d9w0-f6a5-3535-11a3-9c8c88d10192`, the following request will return `true`:

    `/wiki/rest/api/content/123/restriction/byOperation/read/user?accountId=384093:32b4d9w0-f6a5-3535-
    11a3-9c8c88d10192`

    Note that a response of `true` does not guarantee that the user can view the page, as it does not
    account for
    account-inherited restrictions, space permissions, or even product access. For more
    information, see [Confluence permissions](https://confluence.atlassian.com/x/_AozKw).

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content.

    Args:
        id (str):
        operation_key (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
operation_key=operation_key,
key=key,
username=username,
account_id=account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

