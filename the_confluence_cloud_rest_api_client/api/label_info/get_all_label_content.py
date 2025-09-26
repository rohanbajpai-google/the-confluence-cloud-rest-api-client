from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_all_label_content_type import GetAllLabelContentType
from ...models.label_details import LabelDetails
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    name: str,
    type_: Union[Unset, GetAllLabelContentType] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["name"] = name

    json_type_: Union[Unset, str] = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/label",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, LabelDetails]]:
    if response.status_code == 200:
        response_200 = LabelDetails.from_dict(response.json())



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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, LabelDetails]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    name: str,
    type_: Union[Unset, GetAllLabelContentType] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, LabelDetails]]:
    """ Get label information

     Returns label information and a list of contents associated with the label.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission). Only contents
    that the user is permitted to view is returned.

    Args:
        name (str):
        type_ (Union[Unset, GetAllLabelContentType]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LabelDetails]]
     """


    kwargs = _get_kwargs(
        name=name,
type_=type_,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    name: str,
    type_: Union[Unset, GetAllLabelContentType] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, LabelDetails]]:
    """ Get label information

     Returns label information and a list of contents associated with the label.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission). Only contents
    that the user is permitted to view is returned.

    Args:
        name (str):
        type_ (Union[Unset, GetAllLabelContentType]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LabelDetails]
     """


    return sync_detailed(
        client=client,
name=name,
type_=type_,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    name: str,
    type_: Union[Unset, GetAllLabelContentType] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, LabelDetails]]:
    """ Get label information

     Returns label information and a list of contents associated with the label.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission). Only contents
    that the user is permitted to view is returned.

    Args:
        name (str):
        type_ (Union[Unset, GetAllLabelContentType]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LabelDetails]]
     """


    kwargs = _get_kwargs(
        name=name,
type_=type_,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    name: str,
    type_: Union[Unset, GetAllLabelContentType] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, LabelDetails]]:
    """ Get label information

     Returns label information and a list of contents associated with the label.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission). Only contents
    that the user is permitted to view is returned.

    Args:
        name (str):
        type_ (Union[Unset, GetAllLabelContentType]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LabelDetails]
     """


    return (await asyncio_detailed(
        client=client,
name=name,
type_=type_,
start=start,
limit=limit,

    )).parsed
