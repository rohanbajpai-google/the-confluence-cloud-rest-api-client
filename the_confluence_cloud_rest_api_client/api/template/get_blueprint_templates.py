from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.blueprint_template_array import BlueprintTemplateArray
from ...models.get_blueprint_templates_expand_item import GetBlueprintTemplatesExpandItem
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    space_key: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[GetBlueprintTemplatesExpandItem]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["spaceKey"] = space_key

    params["start"] = start

    params["limit"] = limit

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
        "url": "/wiki/rest/api/template/blueprint",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, BlueprintTemplateArray]]:
    if response.status_code == 200:
        response_200 = BlueprintTemplateArray.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, BlueprintTemplateArray]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    space_key: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[GetBlueprintTemplatesExpandItem]] = UNSET,

) -> Response[Union[Any, BlueprintTemplateArray]]:
    """ Get blueprint templates

     Returns all templates provided by blueprints. Use this method to retrieve
    all global blueprint templates or all blueprint templates in a space.

    Note, all global blueprints are inherited by each space. Space blueprints
    can be customised without affecting the global blueprints.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view blueprints for the space and permission
    to access the Confluence site ('Can use' global permission) to view global blueprints.

    Args:
        space_key (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[GetBlueprintTemplatesExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, BlueprintTemplateArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
start=start,
limit=limit,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    space_key: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[GetBlueprintTemplatesExpandItem]] = UNSET,

) -> Optional[Union[Any, BlueprintTemplateArray]]:
    """ Get blueprint templates

     Returns all templates provided by blueprints. Use this method to retrieve
    all global blueprint templates or all blueprint templates in a space.

    Note, all global blueprints are inherited by each space. Space blueprints
    can be customised without affecting the global blueprints.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view blueprints for the space and permission
    to access the Confluence site ('Can use' global permission) to view global blueprints.

    Args:
        space_key (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[GetBlueprintTemplatesExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, BlueprintTemplateArray]
     """


    return sync_detailed(
        client=client,
space_key=space_key,
start=start,
limit=limit,
expand=expand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    space_key: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[GetBlueprintTemplatesExpandItem]] = UNSET,

) -> Response[Union[Any, BlueprintTemplateArray]]:
    """ Get blueprint templates

     Returns all templates provided by blueprints. Use this method to retrieve
    all global blueprint templates or all blueprint templates in a space.

    Note, all global blueprints are inherited by each space. Space blueprints
    can be customised without affecting the global blueprints.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view blueprints for the space and permission
    to access the Confluence site ('Can use' global permission) to view global blueprints.

    Args:
        space_key (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[GetBlueprintTemplatesExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, BlueprintTemplateArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
start=start,
limit=limit,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    space_key: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[GetBlueprintTemplatesExpandItem]] = UNSET,

) -> Optional[Union[Any, BlueprintTemplateArray]]:
    """ Get blueprint templates

     Returns all templates provided by blueprints. Use this method to retrieve
    all global blueprint templates or all blueprint templates in a space.

    Note, all global blueprints are inherited by each space. Space blueprints
    can be customised without affecting the global blueprints.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view blueprints for the space and permission
    to access the Confluence site ('Can use' global permission) to view global blueprints.

    Args:
        space_key (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[GetBlueprintTemplatesExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, BlueprintTemplateArray]
     """


    return (await asyncio_detailed(
        client=client,
space_key=space_key,
start=start,
limit=limit,
expand=expand,

    )).parsed
