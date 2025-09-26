from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_relationship_expand_item import GetRelationshipExpandItem
from ...models.get_relationship_source_type import GetRelationshipSourceType
from ...models.get_relationship_target_type import GetRelationshipTargetType
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    relation_name: str,
    source_type: GetRelationshipSourceType,
    source_key: str,
    target_type: GetRelationshipTargetType,
    target_key: str,
    *,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[GetRelationshipExpandItem]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["sourceStatus"] = source_status

    params["targetStatus"] = target_status

    params["sourceVersion"] = source_version

    params["targetVersion"] = target_version

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item = expand_item_data.value
            json_expand.append(expand_item)


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/relation/{relation_name}/from/{source_type}/{source_key}/to/{target_type}/{target_key}".format(relation_name=relation_name,source_type=source_type,source_key=source_key,target_type=target_type,target_key=target_key,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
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
    relation_name: str,
    source_type: GetRelationshipSourceType,
    source_key: str,
    target_type: GetRelationshipTargetType,
    target_key: str,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[GetRelationshipExpandItem]] = UNSET,

) -> Response[Any]:
    """ Find relationship from source to target

     Find whether a particular type of relationship exists from a source
    entity to a target entity. Note, relationships are one way.

    For example, you can use this method to find whether the current user has
    selected a particular page as a favorite (i.e. 'save for later'):
    `GET /wiki/rest/api/relation/favourite/from/user/current/to/content/123`

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view both the target entity and source entity.

    Args:
        relation_name (str):
        source_type (GetRelationshipSourceType):
        source_key (str):
        target_type (GetRelationshipTargetType):
        target_key (str):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):
        expand (Union[Unset, list[GetRelationshipExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        relation_name=relation_name,
source_type=source_type,
source_key=source_key,
target_type=target_type,
target_key=target_key,
source_status=source_status,
target_status=target_status,
source_version=source_version,
target_version=target_version,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    relation_name: str,
    source_type: GetRelationshipSourceType,
    source_key: str,
    target_type: GetRelationshipTargetType,
    target_key: str,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[GetRelationshipExpandItem]] = UNSET,

) -> Response[Any]:
    """ Find relationship from source to target

     Find whether a particular type of relationship exists from a source
    entity to a target entity. Note, relationships are one way.

    For example, you can use this method to find whether the current user has
    selected a particular page as a favorite (i.e. 'save for later'):
    `GET /wiki/rest/api/relation/favourite/from/user/current/to/content/123`

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view both the target entity and source entity.

    Args:
        relation_name (str):
        source_type (GetRelationshipSourceType):
        source_key (str):
        target_type (GetRelationshipTargetType):
        target_key (str):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):
        expand (Union[Unset, list[GetRelationshipExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        relation_name=relation_name,
source_type=source_type,
source_key=source_key,
target_type=target_type,
target_key=target_key,
source_status=source_status,
target_status=target_status,
source_version=source_version,
target_version=target_version,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

