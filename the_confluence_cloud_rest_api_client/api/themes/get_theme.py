from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.theme import Theme
from typing import cast



def _get_kwargs(
    theme_key: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/settings/theme/{theme_key}".format(theme_key=theme_key,),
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
    theme_key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, Theme]]:
    """ Get theme

     Returns a theme. This includes information about the theme name,
    description, and icon.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        theme_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
     """


    kwargs = _get_kwargs(
        theme_key=theme_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    theme_key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, Theme]]:
    """ Get theme

     Returns a theme. This includes information about the theme name,
    description, and icon.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        theme_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return sync_detailed(
        theme_key=theme_key,
client=client,

    ).parsed

async def asyncio_detailed(
    theme_key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, Theme]]:
    """ Get theme

     Returns a theme. This includes information about the theme name,
    description, and icon.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        theme_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
     """


    kwargs = _get_kwargs(
        theme_key=theme_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    theme_key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, Theme]]:
    """ Get theme

     Returns a theme. This includes information about the theme name,
    description, and icon.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: None

    Args:
        theme_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return (await asyncio_detailed(
        theme_key=theme_key,
client=client,

    )).parsed
