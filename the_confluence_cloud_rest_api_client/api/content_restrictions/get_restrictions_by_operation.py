from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_restrictions_by_operation_expand_item import GetRestrictionsByOperationExpandItem
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    *,
    expand: Union[Unset, list[GetRestrictionsByOperationExpandItem]] = UNSET,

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
        "url": "/wiki/rest/api/content/{id}/restriction/byOperation".format(id=id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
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
    expand: Union[Unset, list[GetRestrictionsByOperationExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get restrictions by operation

     Returns restrictions on a piece of content by operation. This method is
    similar to [Get restrictions](#api-content-id-restriction-get) except that
    the operations are properties of the return object, rather than items in
    a results array.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content.

    Args:
        id (str):
        expand (Union[Unset, list[GetRestrictionsByOperationExpandItem]]):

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
    expand: Union[Unset, list[GetRestrictionsByOperationExpandItem]] = UNSET,

) -> Response[Any]:
    """ Get restrictions by operation

     Returns restrictions on a piece of content by operation. This method is
    similar to [Get restrictions](#api-content-id-restriction-get) except that
    the operations are properties of the return object, rather than items in
    a results array.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the content.

    Args:
        id (str):
        expand (Union[Unset, list[GetRestrictionsByOperationExpandItem]]):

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

