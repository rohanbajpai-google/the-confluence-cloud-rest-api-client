from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_restrictions_expand_item import AddRestrictionsExpandItem
from ...models.content_restriction_add_or_update_array_type_0 import ContentRestrictionAddOrUpdateArrayType0
from ...models.content_restriction_update import ContentRestrictionUpdate
from ...types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union



def _get_kwargs(
    id: str,
    *,
    body: Union['ContentRestrictionAddOrUpdateArrayType0', list['ContentRestrictionUpdate']],
    expand: Union[Unset, list[AddRestrictionsExpandItem]] = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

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
        "method": "post",
        "url": "/wiki/rest/api/content/{id}/restriction".format(id=id,),
        "params": params,
    }

    _kwargs["json"]: Union[dict[str, Any], list[dict[str, Any]]]
    if isinstance(body, ContentRestrictionAddOrUpdateArrayType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = []
        for componentsschemas_content_restriction_add_or_update_array_type_1_item_data in body:
            componentsschemas_content_restriction_add_or_update_array_type_1_item = componentsschemas_content_restriction_add_or_update_array_type_1_item_data.to_dict()
            _kwargs["json"].append(componentsschemas_content_restriction_add_or_update_array_type_1_item)





    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: Union['ContentRestrictionAddOrUpdateArrayType0', list['ContentRestrictionUpdate']],
    expand: Union[Unset, list[AddRestrictionsExpandItem]] = UNSET,

) -> Response[Any]:
    """ Add restrictions

     Adds restrictions to a piece of content. Note, this does not change any
    existing restrictions on the content.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        expand (Union[Unset, list[AddRestrictionsExpandItem]]):
        body (Union['ContentRestrictionAddOrUpdateArrayType0', list['ContentRestrictionUpdate']]):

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
    body: Union['ContentRestrictionAddOrUpdateArrayType0', list['ContentRestrictionUpdate']],
    expand: Union[Unset, list[AddRestrictionsExpandItem]] = UNSET,

) -> Response[Any]:
    """ Add restrictions

     Adds restrictions to a piece of content. Note, this does not change any
    existing restrictions on the content.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        expand (Union[Unset, list[AddRestrictionsExpandItem]]):
        body (Union['ContentRestrictionAddOrUpdateArrayType0', list['ContentRestrictionUpdate']]):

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

