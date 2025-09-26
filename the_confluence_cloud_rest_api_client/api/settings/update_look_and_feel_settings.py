from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.look_and_feel import LookAndFeel
from ...models.look_and_feel_with_links import LookAndFeelWithLinks
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    body: LookAndFeel,
    space_key: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["spaceKey"] = space_key


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/settings/lookandfeel/custom",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, LookAndFeelWithLinks]]:
    if response.status_code == 200:
        response_200 = LookAndFeelWithLinks.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, LookAndFeelWithLinks]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LookAndFeel,
    space_key: Union[Unset, str] = UNSET,

) -> Response[Union[Any, LookAndFeelWithLinks]]:
    """ Update look and feel settings

     Updates the look and feel settings for the site or for a single space.
    If custom settings exist, they are updated. If no custom settings exist,
    then a set of custom settings is created.

    Note, if a theme is selected for a space, the space look and feel settings
    are provided by the theme and cannot be overridden.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (Union[Unset, str]):
        body (LookAndFeel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LookAndFeelWithLinks]]
     """


    kwargs = _get_kwargs(
        body=body,
space_key=space_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: LookAndFeel,
    space_key: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, LookAndFeelWithLinks]]:
    """ Update look and feel settings

     Updates the look and feel settings for the site or for a single space.
    If custom settings exist, they are updated. If no custom settings exist,
    then a set of custom settings is created.

    Note, if a theme is selected for a space, the space look and feel settings
    are provided by the theme and cannot be overridden.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (Union[Unset, str]):
        body (LookAndFeel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LookAndFeelWithLinks]
     """


    return sync_detailed(
        client=client,
body=body,
space_key=space_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LookAndFeel,
    space_key: Union[Unset, str] = UNSET,

) -> Response[Union[Any, LookAndFeelWithLinks]]:
    """ Update look and feel settings

     Updates the look and feel settings for the site or for a single space.
    If custom settings exist, they are updated. If no custom settings exist,
    then a set of custom settings is created.

    Note, if a theme is selected for a space, the space look and feel settings
    are provided by the theme and cannot be overridden.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (Union[Unset, str]):
        body (LookAndFeel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LookAndFeelWithLinks]]
     """


    kwargs = _get_kwargs(
        body=body,
space_key=space_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: LookAndFeel,
    space_key: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, LookAndFeelWithLinks]]:
    """ Update look and feel settings

     Updates the look and feel settings for the site or for a single space.
    If custom settings exist, they are updated. If no custom settings exist,
    then a set of custom settings is created.

    Note, if a theme is selected for a space, the space look and feel settings
    are provided by the theme and cannot be overridden.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (Union[Unset, str]):
        body (LookAndFeel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LookAndFeelWithLinks]
     """


    return (await asyncio_detailed(
        client=client,
body=body,
space_key=space_key,

    )).parsed
