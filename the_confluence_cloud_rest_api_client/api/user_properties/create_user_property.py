from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.user_property_create import UserPropertyCreate
from typing import cast



def _get_kwargs(
    user_id: str,
    key: str,
    *,
    body: UserPropertyCreate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/user/{user_id}/property/{key}".format(user_id=user_id,key=key,),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 201:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
        return None

    if response.status_code == 409:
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
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: UserPropertyCreate,

) -> Response[Any]:
    """ Create user property by key

     Creates a property for a user. For more information  about user properties, see [Confluence entity
    properties]
    (https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    `Note:` the number of properties which could be created per app in a tenant for each user might be
    restricted by fixed system limits.
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):
        body (UserPropertyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
key=key,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    user_id: str,
    key: str,
    *,
    client: AuthenticatedClient,
    body: UserPropertyCreate,

) -> Response[Any]:
    """ Create user property by key

     Creates a property for a user. For more information  about user properties, see [Confluence entity
    properties]
    (https://developer.atlassian.com/cloud/confluence/confluence-entity-properties/).
    `Note`, these properties stored against a user are on a Confluence site level and not space/content
    level.

    `Note:` the number of properties which could be created per app in a tenant for each user might be
    restricted by fixed system limits.
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        user_id (str):
        key (str):
        body (UserPropertyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        user_id=user_id,
key=key,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

