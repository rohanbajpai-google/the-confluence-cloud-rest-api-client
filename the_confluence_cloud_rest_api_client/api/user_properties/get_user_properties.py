from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.user_property_key_array import UserPropertyKeyArray
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    user_id: str,
    *,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 5,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/user/{user_id}/property".format(user_id=user_id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, UserPropertyKeyArray]]:
    if response.status_code == 200:
        response_200 = UserPropertyKeyArray.from_dict(response.json())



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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, UserPropertyKeyArray]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 5,

) -> Response[Union[Any, UserPropertyKeyArray]]:
    """ Get user properties

     Returns the properties for a user as list of property keys. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserPropertyKeyArray]]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 5,

) -> Optional[Union[Any, UserPropertyKeyArray]]:
    """ Get user properties

     Returns the properties for a user as list of property keys. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserPropertyKeyArray]
     """


    return sync_detailed(
        user_id=user_id,
client=client,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 5,

) -> Response[Union[Any, UserPropertyKeyArray]]:
    """ Get user properties

     Returns the properties for a user as list of property keys. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, UserPropertyKeyArray]]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 5,

) -> Optional[Union[Any, UserPropertyKeyArray]]:
    """ Get user properties

     Returns the properties for a user as list of property keys. For more information
    about user properties, see [Confluence entity
    properties](https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, UserPropertyKeyArray]
     """


    return (await asyncio_detailed(
        user_id=user_id,
client=client,
start=start,
limit=limit,

    )).parsed
