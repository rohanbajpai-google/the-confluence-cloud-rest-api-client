from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_relationship_source_type import CreateRelationshipSourceType
from ...models.create_relationship_target_type import CreateRelationshipTargetType
from ...types import UNSET, Unset
from typing import Union



def _get_kwargs(
    relation_name: str,
    source_type: CreateRelationshipSourceType,
    source_key: str,
    target_type: CreateRelationshipTargetType,
    target_key: str,
    *,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["sourceStatus"] = source_status

    params["targetStatus"] = target_status

    params["sourceVersion"] = source_version

    params["targetVersion"] = target_version


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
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
    source_type: CreateRelationshipSourceType,
    source_key: str,
    target_type: CreateRelationshipTargetType,
    target_key: str,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,

) -> Response[Any]:
    """ Create relationship

     Creates a relationship between two entities (user, space, content). The
    'favourite' relationship is supported by default, but you can use this method
    to create any type of relationship between two entities.

    For example, the following method creates a 'sibling' relationship between
    two pieces of content:
    `PUT /wiki/rest/api/relation/sibling/from/content/123/to/content/456`

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        relation_name (str):
        source_type (CreateRelationshipSourceType):
        source_key (str):
        target_type (CreateRelationshipTargetType):
        target_key (str):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):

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

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    relation_name: str,
    source_type: CreateRelationshipSourceType,
    source_key: str,
    target_type: CreateRelationshipTargetType,
    target_key: str,
    *,
    client: AuthenticatedClient,
    source_status: Union[Unset, str] = UNSET,
    target_status: Union[Unset, str] = UNSET,
    source_version: Union[Unset, int] = UNSET,
    target_version: Union[Unset, int] = UNSET,

) -> Response[Any]:
    """ Create relationship

     Creates a relationship between two entities (user, space, content). The
    'favourite' relationship is supported by default, but you can use this method
    to create any type of relationship between two entities.

    For example, the following method creates a 'sibling' relationship between
    two pieces of content:
    `PUT /wiki/rest/api/relation/sibling/from/content/123/to/content/456`

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        relation_name (str):
        source_type (CreateRelationshipSourceType):
        source_key (str):
        target_type (CreateRelationshipTargetType):
        target_key (str):
        source_status (Union[Unset, str]):
        target_status (Union[Unset, str]):
        source_version (Union[Unset, int]):
        target_version (Union[Unset, int]):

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

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

