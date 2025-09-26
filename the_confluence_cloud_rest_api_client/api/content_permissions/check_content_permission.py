from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_permission_request import ContentPermissionRequest
from ...models.permission_check_response import PermissionCheckResponse
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: ContentPermissionRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/content/{id}/permission/check".format(id=id,),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, PermissionCheckResponse]]:
    if response.status_code == 200:
        response_200 = PermissionCheckResponse.from_dict(response.json())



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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, PermissionCheckResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ContentPermissionRequest,

) -> Response[Union[Any, PermissionCheckResponse]]:
    """ Check content permissions

     Check if a user or a group can perform an operation to the specified content. The `operation` to
    check
    must be provided. The user’s account ID or the ID of the group can be provided in the `subject` to
    check
    permissions against a specified user or group. The following permission checks are done to make sure
    that the
    user or group has the proper access:

    - site permissions
    - space permissions
    - content restrictions

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission) if checking permission for
    self,
    otherwise 'Confluence Administrator' global permission is required.

    Args:
        id (str):
        body (ContentPermissionRequest): This object represents the request for the content
            permission check API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, PermissionCheckResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ContentPermissionRequest,

) -> Optional[Union[Any, PermissionCheckResponse]]:
    """ Check content permissions

     Check if a user or a group can perform an operation to the specified content. The `operation` to
    check
    must be provided. The user’s account ID or the ID of the group can be provided in the `subject` to
    check
    permissions against a specified user or group. The following permission checks are done to make sure
    that the
    user or group has the proper access:

    - site permissions
    - space permissions
    - content restrictions

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission) if checking permission for
    self,
    otherwise 'Confluence Administrator' global permission is required.

    Args:
        id (str):
        body (ContentPermissionRequest): This object represents the request for the content
            permission check API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, PermissionCheckResponse]
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ContentPermissionRequest,

) -> Response[Union[Any, PermissionCheckResponse]]:
    """ Check content permissions

     Check if a user or a group can perform an operation to the specified content. The `operation` to
    check
    must be provided. The user’s account ID or the ID of the group can be provided in the `subject` to
    check
    permissions against a specified user or group. The following permission checks are done to make sure
    that the
    user or group has the proper access:

    - site permissions
    - space permissions
    - content restrictions

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission) if checking permission for
    self,
    otherwise 'Confluence Administrator' global permission is required.

    Args:
        id (str):
        body (ContentPermissionRequest): This object represents the request for the content
            permission check API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, PermissionCheckResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ContentPermissionRequest,

) -> Optional[Union[Any, PermissionCheckResponse]]:
    """ Check content permissions

     Check if a user or a group can perform an operation to the specified content. The `operation` to
    check
    must be provided. The user’s account ID or the ID of the group can be provided in the `subject` to
    check
    permissions against a specified user or group. The following permission checks are done to make sure
    that the
    user or group has the proper access:

    - site permissions
    - space permissions
    - content restrictions

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission) if checking permission for
    self,
    otherwise 'Confluence Administrator' global permission is required.

    Args:
        id (str):
        body (ContentPermissionRequest): This object represents the request for the content
            permission check API.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, PermissionCheckResponse]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
