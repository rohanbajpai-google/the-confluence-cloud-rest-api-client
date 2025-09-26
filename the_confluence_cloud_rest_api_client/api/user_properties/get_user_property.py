from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.user_property import UserProperty
from typing import cast



def _get_kwargs(
    user_id: str,
    key: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/user/{user_id}/property/{key}".format(user_id=user_id,key=key,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, UserProperty]]:
    if response.status_code == 200:
        response_200 = UserProperty.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, UserProperty]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, UserProperty]]:
    """ Get user property

     Returns the property corresponding to `key` for a user. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserProperty]]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
key=key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, UserProperty]]:
    """ Get user property

     Returns the property corresponding to `key` for a user. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserProperty]
     """


    return sync_detailed(
        user_id=user_id,
key=key,
client=client,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, UserProperty]]:
    """ Get user property

     Returns the property corresponding to `key` for a user. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserProperty]]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
key=key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, UserProperty]]:
    """ Get user property

     Returns the property corresponding to `key` for a user. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserProperty]
     """


    return (await asyncio_detailed(
        user_id=user_id,
key=key,
client=client,

    )).parsed
