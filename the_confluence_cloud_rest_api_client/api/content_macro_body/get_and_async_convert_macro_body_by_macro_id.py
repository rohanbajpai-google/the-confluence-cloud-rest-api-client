from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.async_id import AsyncId
from ...models.get_and_async_convert_macro_body_by_macro_id_embedded_content_render import GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender
from ...models.get_and_async_convert_macro_body_by_macro_id_to import GetAndAsyncConvertMacroBodyByMacroIdTo
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    version: int,
    macro_id: str,
    to: GetAndAsyncConvertMacroBodyByMacroIdTo,
    *,
    expand: Union[Unset, list[str]] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    space_key_context: Union[Unset, str] = UNSET,
    embedded_content_render: Union[Unset, GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender] = GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    params["allowCache"] = allow_cache

    params["spaceKeyContext"] = space_key_context

    json_embedded_content_render: Union[Unset, str] = UNSET
    if not isinstance(embedded_content_render, Unset):
        json_embedded_content_render = embedded_content_render.value

    params["embeddedContentRender"] = json_embedded_content_render


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/content/{id}/history/{version}/macro/id/{macro_id}/convert/async/{to}".format(id=id,version=version,macro_id=macro_id,to=to,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, AsyncId]]:
    if response.status_code == 200:
        response_200 = AsyncId.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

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
    id: str,
    version: int,
    macro_id: str,
    to: GetAndAsyncConvertMacroBodyByMacroIdTo,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[str]] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    space_key_context: Union[Unset, str] = UNSET,
    embedded_content_render: Union[Unset, GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender] = GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT,

) -> Response[Union[Any, AsyncId]]:
    r""" Get macro body by macro ID and convert representation Asynchronously

     Returns Async Id of the conversion task which will convert the macro into a content body of the
    desired format.
    The result will be available for 5 minutes after completion of the conversion.

    About the macro ID: When a macro is created in a new version of content,
    Confluence will generate a random ID for it, unless an ID is specified
    (by an app). The macro ID will look similar to this: '884bd9-0cb8-41d5-98be-f80943c14f96'.
    The ID is then persisted as new versions of content are created, and is
    only modified by Confluence if there are conflicting IDs.

    For Forge macros, the value for macro ID is the \"local ID\" of that particular ADF node.
    This value can be retrieved either client-side by calling view.getContext() and accessing
    \"localId\"
    on the resulting object, or server-side by examining the \"local-id\" parameter node inside the
    \"parameters\" node.

    Note that there are other attributes named \"local-id\", but only this particular one is used to
    store the macro ID.

    Example:
    <ac:adf-node type=\"extension\">
      <ac:adf-attribute key=\"extension-type\">com.atlassian.ecosystem</ac:adf-attribute>
      <ac:adf-attribute key=\"parameters\">
          <ac:adf-parameter key=\"local-id\">e9c4aa10-73fa-417c-888d-48c719ae4165</ac:adf-parameter>
      </ac:adf-parameter>
    </ac:adf-node>

    Note, to preserve backwards compatibility this resource will also match on
    the hash of the macro body, even if a macro ID is found. This check will
    eventually become redundant, as macro IDs are generated for pages and
    transparently propagate out to all instances.

    This backwards compatibility logic does not apply to Forge macros; those
    can only be retrieved by their ID.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content that the macro is in.

    Args:
        id (str):
        version (int):
        macro_id (str):
        to (GetAndAsyncConvertMacroBodyByMacroIdTo):
        expand (Union[Unset, list[str]]):
        allow_cache (Union[Unset, bool]):  Default: False.
        space_key_context (Union[Unset, str]):
        embedded_content_render (Union[Unset,
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender]):  Default:
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncId]]
     """


    kwargs = _get_kwargs(
        id=id,
version=version,
macro_id=macro_id,
to=to,
expand=expand,
allow_cache=allow_cache,
space_key_context=space_key_context,
embedded_content_render=embedded_content_render,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    version: int,
    macro_id: str,
    to: GetAndAsyncConvertMacroBodyByMacroIdTo,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[str]] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    space_key_context: Union[Unset, str] = UNSET,
    embedded_content_render: Union[Unset, GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender] = GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT,

) -> Optional[Union[Any, AsyncId]]:
    r""" Get macro body by macro ID and convert representation Asynchronously

     Returns Async Id of the conversion task which will convert the macro into a content body of the
    desired format.
    The result will be available for 5 minutes after completion of the conversion.

    About the macro ID: When a macro is created in a new version of content,
    Confluence will generate a random ID for it, unless an ID is specified
    (by an app). The macro ID will look similar to this: '884bd9-0cb8-41d5-98be-f80943c14f96'.
    The ID is then persisted as new versions of content are created, and is
    only modified by Confluence if there are conflicting IDs.

    For Forge macros, the value for macro ID is the \"local ID\" of that particular ADF node.
    This value can be retrieved either client-side by calling view.getContext() and accessing
    \"localId\"
    on the resulting object, or server-side by examining the \"local-id\" parameter node inside the
    \"parameters\" node.

    Note that there are other attributes named \"local-id\", but only this particular one is used to
    store the macro ID.

    Example:
    <ac:adf-node type=\"extension\">
      <ac:adf-attribute key=\"extension-type\">com.atlassian.ecosystem</ac:adf-attribute>
      <ac:adf-attribute key=\"parameters\">
          <ac:adf-parameter key=\"local-id\">e9c4aa10-73fa-417c-888d-48c719ae4165</ac:adf-parameter>
      </ac:adf-parameter>
    </ac:adf-node>

    Note, to preserve backwards compatibility this resource will also match on
    the hash of the macro body, even if a macro ID is found. This check will
    eventually become redundant, as macro IDs are generated for pages and
    transparently propagate out to all instances.

    This backwards compatibility logic does not apply to Forge macros; those
    can only be retrieved by their ID.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content that the macro is in.

    Args:
        id (str):
        version (int):
        macro_id (str):
        to (GetAndAsyncConvertMacroBodyByMacroIdTo):
        expand (Union[Unset, list[str]]):
        allow_cache (Union[Unset, bool]):  Default: False.
        space_key_context (Union[Unset, str]):
        embedded_content_render (Union[Unset,
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender]):  Default:
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncId]
     """


    return sync_detailed(
        id=id,
version=version,
macro_id=macro_id,
to=to,
client=client,
expand=expand,
allow_cache=allow_cache,
space_key_context=space_key_context,
embedded_content_render=embedded_content_render,

    ).parsed

async def asyncio_detailed(
    id: str,
    version: int,
    macro_id: str,
    to: GetAndAsyncConvertMacroBodyByMacroIdTo,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[str]] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    space_key_context: Union[Unset, str] = UNSET,
    embedded_content_render: Union[Unset, GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender] = GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT,

) -> Response[Union[Any, AsyncId]]:
    r""" Get macro body by macro ID and convert representation Asynchronously

     Returns Async Id of the conversion task which will convert the macro into a content body of the
    desired format.
    The result will be available for 5 minutes after completion of the conversion.

    About the macro ID: When a macro is created in a new version of content,
    Confluence will generate a random ID for it, unless an ID is specified
    (by an app). The macro ID will look similar to this: '884bd9-0cb8-41d5-98be-f80943c14f96'.
    The ID is then persisted as new versions of content are created, and is
    only modified by Confluence if there are conflicting IDs.

    For Forge macros, the value for macro ID is the \"local ID\" of that particular ADF node.
    This value can be retrieved either client-side by calling view.getContext() and accessing
    \"localId\"
    on the resulting object, or server-side by examining the \"local-id\" parameter node inside the
    \"parameters\" node.

    Note that there are other attributes named \"local-id\", but only this particular one is used to
    store the macro ID.

    Example:
    <ac:adf-node type=\"extension\">
      <ac:adf-attribute key=\"extension-type\">com.atlassian.ecosystem</ac:adf-attribute>
      <ac:adf-attribute key=\"parameters\">
          <ac:adf-parameter key=\"local-id\">e9c4aa10-73fa-417c-888d-48c719ae4165</ac:adf-parameter>
      </ac:adf-parameter>
    </ac:adf-node>

    Note, to preserve backwards compatibility this resource will also match on
    the hash of the macro body, even if a macro ID is found. This check will
    eventually become redundant, as macro IDs are generated for pages and
    transparently propagate out to all instances.

    This backwards compatibility logic does not apply to Forge macros; those
    can only be retrieved by their ID.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content that the macro is in.

    Args:
        id (str):
        version (int):
        macro_id (str):
        to (GetAndAsyncConvertMacroBodyByMacroIdTo):
        expand (Union[Unset, list[str]]):
        allow_cache (Union[Unset, bool]):  Default: False.
        space_key_context (Union[Unset, str]):
        embedded_content_render (Union[Unset,
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender]):  Default:
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncId]]
     """


    kwargs = _get_kwargs(
        id=id,
version=version,
macro_id=macro_id,
to=to,
expand=expand,
allow_cache=allow_cache,
space_key_context=space_key_context,
embedded_content_render=embedded_content_render,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    version: int,
    macro_id: str,
    to: GetAndAsyncConvertMacroBodyByMacroIdTo,
    *,
    client: AuthenticatedClient,
    expand: Union[Unset, list[str]] = UNSET,
    allow_cache: Union[Unset, bool] = False,
    space_key_context: Union[Unset, str] = UNSET,
    embedded_content_render: Union[Unset, GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender] = GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT,

) -> Optional[Union[Any, AsyncId]]:
    r""" Get macro body by macro ID and convert representation Asynchronously

     Returns Async Id of the conversion task which will convert the macro into a content body of the
    desired format.
    The result will be available for 5 minutes after completion of the conversion.

    About the macro ID: When a macro is created in a new version of content,
    Confluence will generate a random ID for it, unless an ID is specified
    (by an app). The macro ID will look similar to this: '884bd9-0cb8-41d5-98be-f80943c14f96'.
    The ID is then persisted as new versions of content are created, and is
    only modified by Confluence if there are conflicting IDs.

    For Forge macros, the value for macro ID is the \"local ID\" of that particular ADF node.
    This value can be retrieved either client-side by calling view.getContext() and accessing
    \"localId\"
    on the resulting object, or server-side by examining the \"local-id\" parameter node inside the
    \"parameters\" node.

    Note that there are other attributes named \"local-id\", but only this particular one is used to
    store the macro ID.

    Example:
    <ac:adf-node type=\"extension\">
      <ac:adf-attribute key=\"extension-type\">com.atlassian.ecosystem</ac:adf-attribute>
      <ac:adf-attribute key=\"parameters\">
          <ac:adf-parameter key=\"local-id\">e9c4aa10-73fa-417c-888d-48c719ae4165</ac:adf-parameter>
      </ac:adf-parameter>
    </ac:adf-node>

    Note, to preserve backwards compatibility this resource will also match on
    the hash of the macro body, even if a macro ID is found. This check will
    eventually become redundant, as macro IDs are generated for pages and
    transparently propagate out to all instances.

    This backwards compatibility logic does not apply to Forge macros; those
    can only be retrieved by their ID.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content that the macro is in.

    Args:
        id (str):
        version (int):
        macro_id (str):
        to (GetAndAsyncConvertMacroBodyByMacroIdTo):
        expand (Union[Unset, list[str]]):
        allow_cache (Union[Unset, bool]):  Default: False.
        space_key_context (Union[Unset, str]):
        embedded_content_render (Union[Unset,
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender]):  Default:
            GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender.CURRENT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncId]
     """


    return (await asyncio_detailed(
        id=id,
version=version,
macro_id=macro_id,
to=to,
client=client,
expand=expand,
allow_cache=allow_cache,
space_key_context=space_key_context,
embedded_content_render=embedded_content_render,

    )).parsed
