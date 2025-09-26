from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.space_permission_request import SpacePermissionRequest
from ...models.space_permission_v2 import SpacePermissionV2
from typing import cast



def _get_kwargs(
    space_key: str,
    *,
    body: SpacePermissionRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/space/{space_key}/permission".format(space_key=space_key,),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, SpacePermissionV2]]:
    if response.status_code == 200:
        response_200 = SpacePermissionV2.from_dict(response.json())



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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, SpacePermissionV2]]:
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
    body: SpacePermissionRequest,

) -> Response[Union[Any, SpacePermissionV2]]:
    """ Add new permission to space

     Adds new permission to space.

    If the permission to be added is a group permission, the group can be identified
    by its group name or group id.

    Note: Apps cannot access this REST resource - including when utilizing user impersonation.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (SpacePermissionRequest): This object represents the request for the single space
            permission. Permissions consist of
            one operation object with an accompanying subjects object.

            The following combinations of `operation.key` and `operation.target` values are
            valid for the `operation` object:
            ``` bash
            'create': 'page', 'blogpost', 'comment', 'attachment'
            'read': 'space'
            'delete': 'page', 'blogpost', 'comment', 'attachment', 'space'
            'export': 'space'
            'administer': 'space'
            'archive': 'page'
            'restrict_content': 'space'
            ```

            For example, to enable Delete Own permission, set the `operation` object to the following:
            ```
            "operation": {
                "key": "delete",
                "target": "space"
            }
            ```
            To enable Add/Delete Restrictions permissions, set the `operation` object to the
            following:
            ```
            "operation": {
                "key": "restrict_content",
                "target": "space"
            }
            ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpacePermissionV2]]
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
    body: SpacePermissionRequest,

) -> Optional[Union[Any, SpacePermissionV2]]:
    """ Add new permission to space

     Adds new permission to space.

    If the permission to be added is a group permission, the group can be identified
    by its group name or group id.

    Note: Apps cannot access this REST resource - including when utilizing user impersonation.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (SpacePermissionRequest): This object represents the request for the single space
            permission. Permissions consist of
            one operation object with an accompanying subjects object.

            The following combinations of `operation.key` and `operation.target` values are
            valid for the `operation` object:
            ``` bash
            'create': 'page', 'blogpost', 'comment', 'attachment'
            'read': 'space'
            'delete': 'page', 'blogpost', 'comment', 'attachment', 'space'
            'export': 'space'
            'administer': 'space'
            'archive': 'page'
            'restrict_content': 'space'
            ```

            For example, to enable Delete Own permission, set the `operation` object to the following:
            ```
            "operation": {
                "key": "delete",
                "target": "space"
            }
            ```
            To enable Add/Delete Restrictions permissions, set the `operation` object to the
            following:
            ```
            "operation": {
                "key": "restrict_content",
                "target": "space"
            }
            ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpacePermissionV2]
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
    body: SpacePermissionRequest,

) -> Response[Union[Any, SpacePermissionV2]]:
    """ Add new permission to space

     Adds new permission to space.

    If the permission to be added is a group permission, the group can be identified
    by its group name or group id.

    Note: Apps cannot access this REST resource - including when utilizing user impersonation.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (SpacePermissionRequest): This object represents the request for the single space
            permission. Permissions consist of
            one operation object with an accompanying subjects object.

            The following combinations of `operation.key` and `operation.target` values are
            valid for the `operation` object:
            ``` bash
            'create': 'page', 'blogpost', 'comment', 'attachment'
            'read': 'space'
            'delete': 'page', 'blogpost', 'comment', 'attachment', 'space'
            'export': 'space'
            'administer': 'space'
            'archive': 'page'
            'restrict_content': 'space'
            ```

            For example, to enable Delete Own permission, set the `operation` object to the following:
            ```
            "operation": {
                "key": "delete",
                "target": "space"
            }
            ```
            To enable Add/Delete Restrictions permissions, set the `operation` object to the
            following:
            ```
            "operation": {
                "key": "restrict_content",
                "target": "space"
            }
            ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, SpacePermissionV2]]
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
    body: SpacePermissionRequest,

) -> Optional[Union[Any, SpacePermissionV2]]:
    """ Add new permission to space

     Adds new permission to space.

    If the permission to be added is a group permission, the group can be identified
    by its group name or group id.

    Note: Apps cannot access this REST resource - including when utilizing user impersonation.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Admin' permission for the space.

    Args:
        space_key (str):
        body (SpacePermissionRequest): This object represents the request for the single space
            permission. Permissions consist of
            one operation object with an accompanying subjects object.

            The following combinations of `operation.key` and `operation.target` values are
            valid for the `operation` object:
            ``` bash
            'create': 'page', 'blogpost', 'comment', 'attachment'
            'read': 'space'
            'delete': 'page', 'blogpost', 'comment', 'attachment', 'space'
            'export': 'space'
            'administer': 'space'
            'archive': 'page'
            'restrict_content': 'space'
            ```

            For example, to enable Delete Own permission, set the `operation` object to the following:
            ```
            "operation": {
                "key": "delete",
                "target": "space"
            }
            ```
            To enable Add/Delete Restrictions permissions, set the `operation` object to the
            following:
            ```
            "operation": {
                "key": "restrict_content",
                "target": "space"
            }
            ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, SpacePermissionV2]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,
body=body,

    )).parsed
