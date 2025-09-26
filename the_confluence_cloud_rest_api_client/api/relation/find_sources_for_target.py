from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.find_sources_for_target_expand_item import FindSourcesForTargetExpandItem
from ...models.find_sources_for_target_source_type import FindSourcesForTargetSourceType
from ...models.find_sources_for_target_target_type import FindSourcesForTargetTargetType
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    relation_name: str,
    target_type: FindSourcesForTargetTargetType,
    target_key: str,
    source_type: FindSourcesForTargetSourceType,
    *,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[FindSourcesForTargetExpandItem]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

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

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/relation/{relation_name}/to/{target_type}/{target_key}/from/{source_type}".format(relation_name=relation_name,target_type=target_type,target_key=target_key,source_type=source_type,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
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
    target_type: FindSourcesForTargetTargetType,
    target_key: str,
    source_type: FindSourcesForTargetSourceType,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[FindSourcesForTargetExpandItem]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    """ Find source entities related to a target entity

     Returns all target entities that have a particular relationship to the
    source entity. Note, relationships are one way.

    For example, the following method finds all users that have a 'collaborator'
    relationship to a piece of content with an ID of '1234':
    `GET /wiki/rest/api/relation/collaborator/to/content/1234/from/user`
    Note, 'collaborator' is an example custom relationship type.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view both the target entity and source entity.

    Args:
        relation_name (str):
        target_type (FindSourcesForTargetTargetType):
        target_key (str):
        source_type (FindSourcesForTargetSourceType):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):
        expand (Union[Unset, list[FindSourcesForTargetExpandItem]]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        relation_name=relation_name,
target_type=target_type,
target_key=target_key,
source_type=source_type,
source_status=source_status,
target_status=target_status,
source_version=source_version,
target_version=target_version,
expand=expand,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    relation_name: str,
    target_type: FindSourcesForTargetTargetType,
    target_key: str,
    source_type: FindSourcesForTargetSourceType,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[FindSourcesForTargetExpandItem]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    """ Find source entities related to a target entity

     Returns all target entities that have a particular relationship to the
    source entity. Note, relationships are one way.

    For example, the following method finds all users that have a 'collaborator'
    relationship to a piece of content with an ID of '1234':
    `GET /wiki/rest/api/relation/collaborator/to/content/1234/from/user`
    Note, 'collaborator' is an example custom relationship type.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view both the target entity and source entity.

    Args:
        relation_name (str):
        target_type (FindSourcesForTargetTargetType):
        target_key (str):
        source_type (FindSourcesForTargetSourceType):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):
        expand (Union[Unset, list[FindSourcesForTargetExpandItem]]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        relation_name=relation_name,
target_type=target_type,
target_key=target_key,
source_type=source_type,
source_status=source_status,
target_status=target_status,
source_version=source_version,
target_version=target_version,
expand=expand,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

