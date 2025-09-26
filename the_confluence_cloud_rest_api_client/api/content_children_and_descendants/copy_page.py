from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.copy_page_request import CopyPageRequest
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    *,
    body: CopyPageRequest,
    expand: Union[Unset, list[str]] = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/content/{id}/copy".format(id=id,),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    id: str,
    *,
    client: AuthenticatedClient,
    body: CopyPageRequest,
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    """ Copy single page

     Copies a single page and its associated properties, permissions, attachments, and custom contents.
     The `id` path parameter refers to the content ID of the page to copy. The target of the page to be
    copied
     is defined using the `destination` in the request body and can be one of the following types.

      - `space`: page will be copied to the specified space as a root page on the space
      - `parent_page`: page will be copied as a child of the specified parent page
      - `parent_content`: page will be copied as a child of the specified parent content
      - `existing_page`: page will be copied and replace the specified page

    By default, the following objects are expanded: `space`, `history`, `version`.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: 'Add' permission for the
    space that the content will be copied in and permission to update the content if copying to an
    `existing_page`.

    Args:
        id (str):
        expand (Union[Unset, list[str]]):
        body (CopyPageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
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
    body: CopyPageRequest,
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    """ Copy single page

     Copies a single page and its associated properties, permissions, attachments, and custom contents.
     The `id` path parameter refers to the content ID of the page to copy. The target of the page to be
    copied
     is defined using the `destination` in the request body and can be one of the following types.

      - `space`: page will be copied to the specified space as a root page on the space
      - `parent_page`: page will be copied as a child of the specified parent page
      - `parent_content`: page will be copied as a child of the specified parent content
      - `existing_page`: page will be copied and replace the specified page

    By default, the following objects are expanded: `space`, `history`, `version`.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**: 'Add' permission for the
    space that the content will be copied in and permission to update the content if copying to an
    `existing_page`.

    Args:
        id (str):
        expand (Union[Unset, list[str]]):
        body (CopyPageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

