from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    space_key: str,
    *,
    state_id: int,
    expand: Union[Unset, list[str]] = UNSET,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["state-id"] = state_id

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    params["limit"] = limit

    params["start"] = start


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/space/{space_key}/state/content".format(space_key=space_key,),
        "params": params,
    }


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
    space_key: str,
    *,
    client: AuthenticatedClient,
    state_id: int,
    expand: Union[Unset, list[str]] = UNSET,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = UNSET,

) -> Response[Any]:
    """ Get content in space with given content state

     Returns all content that has the provided content state in a space.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space.

    Args:
        space_key (str):
        state_id (int):
        expand (Union[Unset, list[str]]):
        limit (Union[Unset, int]):  Default: 25.
        start (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
state_id=state_id,
expand=expand,
limit=limit,
start=start,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,
    state_id: int,
    expand: Union[Unset, list[str]] = UNSET,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = UNSET,

) -> Response[Any]:
    """ Get content in space with given content state

     Returns all content that has the provided content state in a space.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space.

    Args:
        space_key (str):
        state_id (int):
        expand (Union[Unset, list[str]]):
        limit (Union[Unset, int]):  Default: 25.
        start (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
state_id=state_id,
expand=expand,
limit=limit,
start=start,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

