from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset
from typing import Union



def _get_kwargs(
    label_name: str,
    *,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,
    x_atlassian_token: str = 'no-check',

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Atlassian-Token"] = x_atlassian_token



    

    params: dict[str, Any] = {}

    params["key"] = key

    params["username"] = username

    params["accountId"] = account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/user/watch/label/{label_name}".format(label_name=label_name,),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 204:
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
    label_name: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,
    x_atlassian_token: str = 'no-check',

) -> Response[Any]:
    """ Add label watcher

     Adds a user as a watcher to a label. Choose the user by doing one of the
    following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    Note, you must add the `X-Atlassian-Token: no-check` header when making a
    request, as this operation has XSRF protection.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        label_name (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):
        x_atlassian_token (str):  Default: 'no-check'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        label_name=label_name,
key=key,
username=username,
account_id=account_id,
x_atlassian_token=x_atlassian_token,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    label_name: str,
    *,
    client: AuthenticatedClient,
    key: Union[Unset, str] = UNSET,
    username: Union[Unset, str] = UNSET,
    account_id: Union[Unset, str] = UNSET,
    x_atlassian_token: str = 'no-check',

) -> Response[Any]:
    """ Add label watcher

     Adds a user as a watcher to a label. Choose the user by doing one of the
    following:

    - Specify a user via a query parameter: Use the `accountId` to identify the user.
    - Do not specify a user: The currently logged-in user will be used.

    Note, you must add the `X-Atlassian-Token: no-check` header when making a
    request, as this operation has XSRF protection.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission if specifying a user, otherwise
    permission to access the Confluence site ('Can use' global permission).

    Args:
        label_name (str):
        key (Union[Unset, str]):
        username (Union[Unset, str]):
        account_id (Union[Unset, str]):
        x_atlassian_token (str):  Default: 'no-check'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        label_name=label_name,
key=key,
username=username,
account_id=account_id,
x_atlassian_token=x_atlassian_token,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

