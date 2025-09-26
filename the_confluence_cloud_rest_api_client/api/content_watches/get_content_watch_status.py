from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.user_watch import UserWatch
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    content_id: str,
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
        "url": "/wiki/rest/api/user/watch/content/{content_id}".format(content_id=content_id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, UserWatch]]:
    if response.status_code == 200:
        response_200 = UserWatch.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, UserWatch]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    content_id: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Response[Union[Any, UserWatch]]:
    """ Get content watch status

     Returns whether a user is watching a piece of content. Choose the user by
    doing one of the following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        content_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserWatch]]
     """


    kwargs = _get_kwargs(
        content_id=content_id,
key=key,
username=username,
account_id=account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    content_id: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, UserWatch]]:
    """ Get content watch status

     Returns whether a user is watching a piece of content. Choose the user by
    doing one of the following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        content_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserWatch]
     """


    return sync_detailed(
        content_id=content_id,
client=client,
key=key,
username=username,
account_id=account_id,

    ).parsed

async def asyncio_detailed(
    content_id: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Response[Union[Any, UserWatch]]:
    """ Get content watch status

     Returns whether a user is watching a piece of content. Choose the user by
    doing one of the following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        content_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserWatch]]
     """


    kwargs = _get_kwargs(
        content_id=content_id,
key=key,
username=username,
account_id=account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    content_id: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, UserWatch]]:
    """ Get content watch status

     Returns whether a user is watching a piece of content. Choose the user by
    doing one of the following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        content_id (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserWatch]
     """


    return (await asyncio_detailed(
        content_id=content_id,
client=client,
key=key,
username=username,
account_id=account_id,

    )).parsed
