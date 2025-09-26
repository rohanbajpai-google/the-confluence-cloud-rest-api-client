from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_content_descendants_expand_item import GetContentDescendantsExpandItem
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    *,
    expand: Union[Unset, list[GetContentDescendantsExpandItem]] = UNSET,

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
        "url": "/wiki/rest/api/content/{id}/descendant".format(id=id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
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
    id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentDescendantsExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get content descendants

     Returns a map of the descendants of a piece of content. This is similar
    to [Get content children](#api-content-id-child-get), except that this
    method returns child pages at all levels, rather than just the direct
    child pages.

    A piece of content has different types of descendants, depending on its type:

    - `page`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`, `attachment`
    - `whiteboard`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `database`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `embed`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `folder`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `blogpost`: descendant is `comment`, `attachment`
    - `attachment`: descendant is `comment`
    - `comment`: descendant is `attachment`

    The map will always include all descendant types that are valid for the content.
    However, if the content has no instances of a descendant type, the map will
    contain an empty array for that descendant type.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if it
    is a page.

    Args:
        id (str):
        expand (Union[Unset, list[GetContentDescendantsExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[GetContentDescendantsExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get content descendants

     Returns a map of the descendants of a piece of content. This is similar
    to [Get content children](#api-content-id-child-get), except that this
    method returns child pages at all levels, rather than just the direct
    child pages.

    A piece of content has different types of descendants, depending on its type:

    - `page`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`, `attachment`
    - `whiteboard`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `database`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `embed`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `folder`: descendant is `page`, `whiteboard`, `database`, `embed`, `folder`, `comment`,
    `attachment`
    - `blogpost`: descendant is `comment`, `attachment`
    - `attachment`: descendant is `comment`
    - `comment`: descendant is `attachment`

    The map will always include all descendant types that are valid for the content.
    However, if the content has no instances of a descendant type, the map will
    contain an empty array for that descendant type.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if it
    is a page.

    Args:
        id (str):
        expand (Union[Unset, list[GetContentDescendantsExpandItem]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

