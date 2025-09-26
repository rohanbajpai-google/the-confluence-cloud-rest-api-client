from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_anonymous_user_expand_item import GetAnonymousUserExpandItem
from ...models.user_anonymous import UserAnonymous
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    expand: Union[Unset, list[GetAnonymousUserExpandItem]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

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
        "url": "/wiki/rest/api/user/anonymous",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, UserAnonymous]]:
    if response.status_code == 200:
        response_200 = UserAnonymous.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, UserAnonymous]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetAnonymousUserExpandItem]] = UNSET,

) -> Response[Union[Any, UserAnonymous]]:
    """ Get anonymous user

     Returns information about how anonymous users are represented, like the
    profile picture and display name.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        expand (Union[Unset, list[GetAnonymousUserExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserAnonymous]]
     """


    kwargs = _get_kwargs(
        expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetAnonymousUserExpandItem]] = UNSET,

) -> Optional[Union[Any, UserAnonymous]]:
    """ Get anonymous user

     Returns information about how anonymous users are represented, like the
    profile picture and display name.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        expand (Union[Unset, list[GetAnonymousUserExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserAnonymous]
     """


    return sync_detailed(
        client=client,
expand=expand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetAnonymousUserExpandItem]] = UNSET,

) -> Response[Union[Any, UserAnonymous]]:
    """ Get anonymous user

     Returns information about how anonymous users are represented, like the
    profile picture and display name.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        expand (Union[Unset, list[GetAnonymousUserExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserAnonymous]]
     """


    kwargs = _get_kwargs(
        expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetAnonymousUserExpandItem]] = UNSET,

) -> Optional[Union[Any, UserAnonymous]]:
    """ Get anonymous user

     Returns information about how anonymous users are represented, like the
    profile picture and display name.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        expand (Union[Unset, list[GetAnonymousUserExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserAnonymous]
     """


    return (await asyncio_detailed(
        client=client,
expand=expand,

    )).parsed
