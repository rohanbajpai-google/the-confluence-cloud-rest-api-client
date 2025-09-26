from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_template import ContentTemplate
from ...models.get_content_template_expand_item import GetContentTemplateExpandItem
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    content_template_id: str,
    *,
    expand: Union[Unset, list[GetContentTemplateExpandItem]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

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
        "url": "/wiki/rest/api/template/{content_template_id}".format(content_template_id=content_template_id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, ContentTemplate]]:
    if response.status_code == 200:
        response_200 = ContentTemplate.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, ContentTemplate]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    content_template_id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentTemplateExpandItem]] = UNSET,

) -> Response[Union[Any, ContentTemplate]]:
    """ Get content template

     Returns a content template. This includes information about template,
    like the name, the space or blueprint that the template is in, the body
    of the template, and more.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view space templates and permission to
    access the Confluence site ('Can use' global permission) to view global templates.

    Args:
        content_template_id (str):
        expand (Union[Unset, list[GetContentTemplateExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentTemplate]]
     """


    kwargs = _get_kwargs(
        content_template_id=content_template_id,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    content_template_id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentTemplateExpandItem]] = UNSET,

) -> Optional[Union[Any, ContentTemplate]]:
    """ Get content template

     Returns a content template. This includes information about template,
    like the name, the space or blueprint that the template is in, the body
    of the template, and more.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view space templates and permission to
    access the Confluence site ('Can use' global permission) to view global templates.

    Args:
        content_template_id (str):
        expand (Union[Unset, list[GetContentTemplateExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentTemplate]
     """


    return sync_detailed(
        content_template_id=content_template_id,
client=client,
expand=expand,

    ).parsed

async def asyncio_detailed(
    content_template_id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentTemplateExpandItem]] = UNSET,

) -> Response[Union[Any, ContentTemplate]]:
    """ Get content template

     Returns a content template. This includes information about template,
    like the name, the space or blueprint that the template is in, the body
    of the template, and more.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view space templates and permission to
    access the Confluence site ('Can use' global permission) to view global templates.

    Args:
        content_template_id (str):
        expand (Union[Unset, list[GetContentTemplateExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentTemplate]]
     """


    kwargs = _get_kwargs(
        content_template_id=content_template_id,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    content_template_id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentTemplateExpandItem]] = UNSET,

) -> Optional[Union[Any, ContentTemplate]]:
    """ Get content template

     Returns a content template. This includes information about template,
    like the name, the space or blueprint that the template is in, the body
    of the template, and more.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space to view space templates and permission to
    access the Confluence site ('Can use' global permission) to view global templates.

    Args:
        content_template_id (str):
        expand (Union[Unset, list[GetContentTemplateExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentTemplate]
     """


    return (await asyncio_detailed(
        content_template_id=content_template_id,
client=client,
expand=expand,

    )).parsed
