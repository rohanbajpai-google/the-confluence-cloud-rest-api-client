from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.theme import Theme
from ...models.theme_update import ThemeUpdate
from typing import cast



def _get_kwargs(
    space_key: str,
    *,
    body: ThemeUpdate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/wiki/rest/api/space/{space_key}/theme".format(space_key=space_key,),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, Theme]]:
    if response.status_code == 200:
        response_200 = Theme.from_dict(response.json())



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
    body: ThemeUpdate,

) -> Response[Union[Any, Theme]]:
    """ Set space theme

     Sets the theme for a space. Note, if you want to reset the space theme to
    the default Confluence theme, use the 'Reset space theme' method instead
    of this method.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (ThemeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    space_key: str,
    *,
    client: AuthenticatedClient,
    body: ThemeUpdate,

) -> Optional[Union[Any, Theme]]:
    """ Set space theme

     Sets the theme for a space. Note, if you want to reset the space theme to
    the default Confluence theme, use the 'Reset space theme' method instead
    of this method.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (ThemeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return sync_detailed(
        space_key=space_key,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,
    body: ThemeUpdate,

) -> Response[Union[Any, Theme]]:
    """ Set space theme

     Sets the theme for a space. Note, if you want to reset the space theme to
    the default Confluence theme, use the 'Reset space theme' method instead
    of this method.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (ThemeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, Theme]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    space_key: str,
    *,
    client: AuthenticatedClient,
    body: ThemeUpdate,

) -> Optional[Union[Any, Theme]]:
    """ Set space theme

     Sets the theme for a space. Note, if you want to reset the space theme to
    the default Confluence theme, use the 'Reset space theme' method instead
    of this method.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (ThemeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, Theme]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,
body=body,

    )).parsed
