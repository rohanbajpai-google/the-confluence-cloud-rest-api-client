from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.theme import Theme
from typing import cast



def _get_kwargs(
    space_key: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/space/{space_key}/theme".format(space_key=space_key,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, Theme]]:
    if response.status_code == 200:
        response_200 = Theme.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, Theme]]:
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

) -> Response[Union[Any, Theme]]:
    """ Get space theme

     Returns the theme selected for a space, if one is set. If no space
    theme is set, this means that the space is inheriting the global look
    and feel settings.

    **[Permissions required](https://confluence.atlassian.com/x/_AozKw)**: ‘View’ permission for the
    space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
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

) -> Optional[Union[Any, Theme]]:
    """ Get space theme

     Returns the theme selected for a space, if one is set. If no space
    theme is set, this means that the space is inheriting the global look
    and feel settings.

    **[Permissions required](https://confluence.atlassian.com/x/_AozKw)**: ‘View’ permission for the
    space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return sync_detailed(
        space_key=space_key,
client=client,

    ).parsed

async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, Theme]]:
    """ Get space theme

     Returns the theme selected for a space, if one is set. If no space
    theme is set, this means that the space is inheriting the global look
    and feel settings.

    **[Permissions required](https://confluence.atlassian.com/x/_AozKw)**: ‘View’ permission for the
    space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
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

) -> Optional[Union[Any, Theme]]:
    """ Get space theme

     Returns the theme selected for a space, if one is set. If no space
    theme is set, this means that the space is inheriting the global look
    and feel settings.

    **[Permissions required](https://confluence.atlassian.com/x/_AozKw)**: ‘View’ permission for the
    space.

    Args:
        space_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,

    )).parsed
