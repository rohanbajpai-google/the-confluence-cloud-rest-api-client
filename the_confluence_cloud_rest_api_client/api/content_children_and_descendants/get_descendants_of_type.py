from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_descendants_of_type_depth import GetDescendantsOfTypeDepth
from ...models.get_descendants_of_type_type import GetDescendantsOfTypeType
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    type_: GetDescendantsOfTypeType,
    *,
    depth: Union[Unset, GetDescendantsOfTypeDepth] = GetDescendantsOfTypeDepth.ALL,
    expand: Union[Unset, list[str]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_depth: Union[Unset, str] = UNSET
    if not isinstance(depth, Unset):
        json_depth = depth.value

    params["depth"] = json_depth

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/content/{id}/descendant/{type_}".format(id=id,type_=type_,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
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
    id: str,
    type_: GetDescendantsOfTypeType,
    *,
    client: AuthenticatedClient,
    depth: Union[Unset, GetDescendantsOfTypeDepth] = GetDescendantsOfTypeDepth.ALL,
    expand: Union[Unset, list[str]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    """ Get content descendants by type

     Returns all descendants of a given type, for a piece of content. This is
    similar to [Get content children by type](#api-content-id-child-type-get),
    except that this method returns child pages at all levels, rather than just
    the direct child pages.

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

    Custom content types that are provided by apps can also be returned.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if it
    is a page.

    Args:
        id (str):
        type_ (GetDescendantsOfTypeType):
        depth (Union[Unset, GetDescendantsOfTypeDepth]):  Default: GetDescendantsOfTypeDepth.ALL.
        expand (Union[Unset, list[str]]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
type_=type_,
depth=depth,
expand=expand,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    type_: GetDescendantsOfTypeType,
    *,
    client: AuthenticatedClient,
    depth: Union[Unset, GetDescendantsOfTypeDepth] = GetDescendantsOfTypeDepth.ALL,
    expand: Union[Unset, list[str]] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    """ Get content descendants by type

     Returns all descendants of a given type, for a piece of content. This is
    similar to [Get content children by type](#api-content-id-child-type-get),
    except that this method returns child pages at all levels, rather than just
    the direct child pages.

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

    Custom content types that are provided by apps can also be returned.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if it
    is a page.

    Args:
        id (str):
        type_ (GetDescendantsOfTypeType):
        depth (Union[Unset, GetDescendantsOfTypeDepth]):  Default: GetDescendantsOfTypeDepth.ALL.
        expand (Union[Unset, list[str]]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
type_=type_,
depth=depth,
expand=expand,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

