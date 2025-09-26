from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_state_settings import ContentStateSettings
from typing import cast



def _get_kwargs(
    space_key: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/space/{space_key}/state/settings".format(space_key=space_key,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, ContentStateSettings]]:
    if response.status_code == 200:
        response_200 = ContentStateSettings.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, ContentStateSettings]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, ContentStateSettings]]:
    """ Get content state settings for space

     Get object describing whether content states are allowed at all, if custom content states or space
    content states
    are restricted, and a list of space content states allowed for the space if they are not restricted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateSettings]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    space_key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, ContentStateSettings]]:
    """ Get content state settings for space

     Get object describing whether content states are allowed at all, if custom content states or space
    content states
    are restricted, and a list of space content states allowed for the space if they are not restricted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateSettings]
     """


    return sync_detailed(
        space_key=space_key,
client=client,

    ).parsed

async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, ContentStateSettings]]:
    """ Get content state settings for space

     Get object describing whether content states are allowed at all, if custom content states or space
    content states
    are restricted, and a list of space content states allowed for the space if they are not restricted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateSettings]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    space_key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, ContentStateSettings]]:
    """ Get content state settings for space

     Get object describing whether content states are allowed at all, if custom content states or space
    content states
    are restricted, and a list of space content states allowed for the space if they are not restricted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateSettings]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,

    )).parsed
