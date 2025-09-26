from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.async_convert_content_body_request_embedded_content_render import AsyncConvertContentBodyRequestEmbeddedContentRender
from ...models.async_convert_content_body_request_to import AsyncConvertContentBodyRequestTo
from ...models.async_id import AsyncId
from ...models.content_body_create import ContentBodyCreate
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    to: AsyncConvertContentBodyRequestTo,
    *,
    body: ContentBodyCreate,
    expand: Union[Unset, list[str]] = UNSET,
    space_key_context: Union[Unset, str] = UNSET,
    content_id_context: Union[Unset, str] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    embedded_content_render: Union[Unset, AsyncConvertContentBodyRequestEmbeddedContentRender] = AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    params["spaceKeyContext"] = space_key_context

    params["contentIdContext"] = content_id_context

    params["allowCache"] = allow_cache

    json_embedded_content_render: Union[Unset, str] = UNSET
    if not isinstance(embedded_content_render, Unset):
        json_embedded_content_render = embedded_content_render.value

    params["embeddedContentRender"] = json_embedded_content_render


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/contentbody/convert/async/{to}".format(to=to,),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, AsyncId]]:
    if response.status_code == 200:
        response_200 = AsyncId.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, AsyncId]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    to: AsyncConvertContentBodyRequestTo,
    *,
    client: AuthenticatedClient,
    body: ContentBodyCreate,
    expand: Union[Unset, list[str]] = UNSET,
    space_key_context: Union[Unset, str] = UNSET,
    content_id_context: Union[Unset, str] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    embedded_content_render: Union[Unset, AsyncConvertContentBodyRequestEmbeddedContentRender] = AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT,

) -> Response[Union[Any, AsyncId]]:
    """ Asynchronously convert content body

     Converts a content body from one format to another format asynchronously.
    Returns the asyncId for the asynchronous task.

    Supported conversions:

    - atlas_doc_format: editor, export_view, storage, styled_view, view
    - storage: atlas_doc_format, editor, export_view, styled_view, view
    - editor: storage

    No other conversions are supported at the moment.
    Once a conversion is completed, it will be available for 5 minutes at the result endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        to (AsyncConvertContentBodyRequestTo):
        expand (Union[Unset, list[str]]):
        space_key_context (Union[Unset, str]):
        content_id_context (Union[Unset, str]):
        allow_cache (Union[Unset, bool]):  Default: False.
        embedded_content_render (Union[Unset,
            AsyncConvertContentBodyRequestEmbeddedContentRender]):  Default:
            AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT.
        body (ContentBodyCreate): This object is used when creating or updating content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncId]]
     """


    kwargs = _get_kwargs(
        to=to,
body=body,
expand=expand,
space_key_context=space_key_context,
content_id_context=content_id_context,
allow_cache=allow_cache,
embedded_content_render=embedded_content_render,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    to: AsyncConvertContentBodyRequestTo,
    *,
    client: AuthenticatedClient,
    body: ContentBodyCreate,
    expand: Union[Unset, list[str]] = UNSET,
    space_key_context: Union[Unset, str] = UNSET,
    content_id_context: Union[Unset, str] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    embedded_content_render: Union[Unset, AsyncConvertContentBodyRequestEmbeddedContentRender] = AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT,

) -> Optional[Union[Any, AsyncId]]:
    """ Asynchronously convert content body

     Converts a content body from one format to another format asynchronously.
    Returns the asyncId for the asynchronous task.

    Supported conversions:

    - atlas_doc_format: editor, export_view, storage, styled_view, view
    - storage: atlas_doc_format, editor, export_view, styled_view, view
    - editor: storage

    No other conversions are supported at the moment.
    Once a conversion is completed, it will be available for 5 minutes at the result endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        to (AsyncConvertContentBodyRequestTo):
        expand (Union[Unset, list[str]]):
        space_key_context (Union[Unset, str]):
        content_id_context (Union[Unset, str]):
        allow_cache (Union[Unset, bool]):  Default: False.
        embedded_content_render (Union[Unset,
            AsyncConvertContentBodyRequestEmbeddedContentRender]):  Default:
            AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT.
        body (ContentBodyCreate): This object is used when creating or updating content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncId]
     """


    return sync_detailed(
        to=to,
client=client,
body=body,
expand=expand,
space_key_context=space_key_context,
content_id_context=content_id_context,
allow_cache=allow_cache,
embedded_content_render=embedded_content_render,

    ).parsed

async def asyncio_detailed(
    to: AsyncConvertContentBodyRequestTo,
    *,
    client: AuthenticatedClient,
    body: ContentBodyCreate,
    expand: Union[Unset, list[str]] = UNSET,
    space_key_context: Union[Unset, str] = UNSET,
    content_id_context: Union[Unset, str] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    embedded_content_render: Union[Unset, AsyncConvertContentBodyRequestEmbeddedContentRender] = AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT,

) -> Response[Union[Any, AsyncId]]:
    """ Asynchronously convert content body

     Converts a content body from one format to another format asynchronously.
    Returns the asyncId for the asynchronous task.

    Supported conversions:

    - atlas_doc_format: editor, export_view, storage, styled_view, view
    - storage: atlas_doc_format, editor, export_view, styled_view, view
    - editor: storage

    No other conversions are supported at the moment.
    Once a conversion is completed, it will be available for 5 minutes at the result endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        to (AsyncConvertContentBodyRequestTo):
        expand (Union[Unset, list[str]]):
        space_key_context (Union[Unset, str]):
        content_id_context (Union[Unset, str]):
        allow_cache (Union[Unset, bool]):  Default: False.
        embedded_content_render (Union[Unset,
            AsyncConvertContentBodyRequestEmbeddedContentRender]):  Default:
            AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT.
        body (ContentBodyCreate): This object is used when creating or updating content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncId]]
     """


    kwargs = _get_kwargs(
        to=to,
body=body,
expand=expand,
space_key_context=space_key_context,
content_id_context=content_id_context,
allow_cache=allow_cache,
embedded_content_render=embedded_content_render,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    to: AsyncConvertContentBodyRequestTo,
    *,
    client: AuthenticatedClient,
    body: ContentBodyCreate,
    expand: Union[Unset, list[str]] = UNSET,
    space_key_context: Union[Unset, str] = UNSET,
    content_id_context: Union[Unset, str] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    embedded_content_render: Union[Unset, AsyncConvertContentBodyRequestEmbeddedContentRender] = AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT,

) -> Optional[Union[Any, AsyncId]]:
    """ Asynchronously convert content body

     Converts a content body from one format to another format asynchronously.
    Returns the asyncId for the asynchronous task.

    Supported conversions:

    - atlas_doc_format: editor, export_view, storage, styled_view, view
    - storage: atlas_doc_format, editor, export_view, styled_view, view
    - editor: storage

    No other conversions are supported at the moment.
    Once a conversion is completed, it will be available for 5 minutes at the result endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        to (AsyncConvertContentBodyRequestTo):
        expand (Union[Unset, list[str]]):
        space_key_context (Union[Unset, str]):
        content_id_context (Union[Unset, str]):
        allow_cache (Union[Unset, bool]):  Default: False.
        embedded_content_render (Union[Unset,
            AsyncConvertContentBodyRequestEmbeddedContentRender]):  Default:
            AsyncConvertContentBodyRequestEmbeddedContentRender.CURRENT.
        body (ContentBodyCreate): This object is used when creating or updating content.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncId]
     """


    return (await asyncio_detailed(
        to=to,
client=client,
body=body,
expand=expand,
space_key_context=space_key_context,
content_id_context=content_id_context,
allow_cache=allow_cache,
embedded_content_render=embedded_content_render,

    )).parsed
