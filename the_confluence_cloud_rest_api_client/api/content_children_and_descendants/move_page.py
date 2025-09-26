from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.move_page_position import MovePagePosition
from ...models.move_page_response_200 import MovePageResponse200
from typing import cast



def _get_kwargs(
    page_id: str,
    position: MovePagePosition,
    target_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/wiki/rest/api/content/{page_id}/move/{position}/{target_id}".format(page_id=page_id,position=position,target_id=target_id,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, MovePageResponse200]]:
    if response.status_code == 200:
        response_200 = MovePageResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, MovePageResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    page_id: str,
    position: MovePagePosition,
    target_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, MovePageResponse200]]:
    """ Move a page to a new location relative to a target page

     Move a page to a new location relative to a target page:

    * `before` - move the page under the same parent as the target, before the target in the list of
    children
    * `after` - move the page under the same parent as the target, after the target in the list of
    children
    * `append` - move the page to be a child of the target

    Caution: This API can move pages to the top level of a space. Top-level pages are difficult to find
    in the UI
    because they do not show up in the page tree display. To avoid this, never use `before` or `after`
    positions
    when the `targetId` is a top-level page.

    Args:
        page_id (str):
        position (MovePagePosition):
        target_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MovePageResponse200]]
     """


    kwargs = _get_kwargs(
        page_id=page_id,
position=position,
target_id=target_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    page_id: str,
    position: MovePagePosition,
    target_id: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, MovePageResponse200]]:
    """ Move a page to a new location relative to a target page

     Move a page to a new location relative to a target page:

    * `before` - move the page under the same parent as the target, before the target in the list of
    children
    * `after` - move the page under the same parent as the target, after the target in the list of
    children
    * `append` - move the page to be a child of the target

    Caution: This API can move pages to the top level of a space. Top-level pages are difficult to find
    in the UI
    because they do not show up in the page tree display. To avoid this, never use `before` or `after`
    positions
    when the `targetId` is a top-level page.

    Args:
        page_id (str):
        position (MovePagePosition):
        target_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MovePageResponse200]
     """


    return sync_detailed(
        page_id=page_id,
position=position,
target_id=target_id,
client=client,

    ).parsed

async def asyncio_detailed(
    page_id: str,
    position: MovePagePosition,
    target_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, MovePageResponse200]]:
    """ Move a page to a new location relative to a target page

     Move a page to a new location relative to a target page:

    * `before` - move the page under the same parent as the target, before the target in the list of
    children
    * `after` - move the page under the same parent as the target, after the target in the list of
    children
    * `append` - move the page to be a child of the target

    Caution: This API can move pages to the top level of a space. Top-level pages are difficult to find
    in the UI
    because they do not show up in the page tree display. To avoid this, never use `before` or `after`
    positions
    when the `targetId` is a top-level page.

    Args:
        page_id (str):
        position (MovePagePosition):
        target_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, MovePageResponse200]]
     """


    kwargs = _get_kwargs(
        page_id=page_id,
position=position,
target_id=target_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    page_id: str,
    position: MovePagePosition,
    target_id: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, MovePageResponse200]]:
    """ Move a page to a new location relative to a target page

     Move a page to a new location relative to a target page:

    * `before` - move the page under the same parent as the target, before the target in the list of
    children
    * `after` - move the page under the same parent as the target, after the target in the list of
    children
    * `append` - move the page to be a child of the target

    Caution: This API can move pages to the top level of a space. Top-level pages are difficult to find
    in the UI
    because they do not show up in the page tree display. To avoid this, never use `before` or `after`
    positions
    when the `targetId` is a top-level page.

    Args:
        page_id (str):
        position (MovePagePosition):
        target_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, MovePageResponse200]
     """


    return (await asyncio_detailed(
        page_id=page_id,
position=position,
target_id=target_id,
client=client,

    )).parsed
