from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_labels_for_space_prefix import GetLabelsForSpacePrefix
from ...models.label_array import LabelArray
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    space_key: str,
    *,
    prefix: Union[Unset, GetLabelsForSpacePrefix] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_prefix: Union[Unset, str] = UNSET
    if not isinstance(prefix, Unset):
        json_prefix = prefix.value

    params["prefix"] = json_prefix

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/space/{space_key}/label".format(space_key=space_key,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, LabelArray]]:
    if response.status_code == 200:
        response_200 = LabelArray.from_dict(response.json())



        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, LabelArray]]:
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
    prefix: Union[Unset, GetLabelsForSpacePrefix] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, LabelArray]]:
    """ Get Space Labels

     Returns a list of labels associated with a space. Can provide a prefix as well as other filters to
    select different types of labels.

    Args:
        space_key (str):
        prefix (Union[Unset, GetLabelsForSpacePrefix]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LabelArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
prefix=prefix,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    space_key: str,
    *,
    client: AuthenticatedClient,
    prefix: Union[Unset, GetLabelsForSpacePrefix] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, LabelArray]]:
    """ Get Space Labels

     Returns a list of labels associated with a space. Can provide a prefix as well as other filters to
    select different types of labels.

    Args:
        space_key (str):
        prefix (Union[Unset, GetLabelsForSpacePrefix]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LabelArray]
     """


    return sync_detailed(
        space_key=space_key,
client=client,
prefix=prefix,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    space_key: str,
    *,
    client: AuthenticatedClient,
    prefix: Union[Unset, GetLabelsForSpacePrefix] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Response[Union[Any, LabelArray]]:
    """ Get Space Labels

     Returns a list of labels associated with a space. Can provide a prefix as well as other filters to
    select different types of labels.

    Args:
        space_key (str):
        prefix (Union[Unset, GetLabelsForSpacePrefix]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LabelArray]]
     """


    kwargs = _get_kwargs(
        space_key=space_key,
prefix=prefix,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    space_key: str,
    *,
    client: AuthenticatedClient,
    prefix: Union[Unset, GetLabelsForSpacePrefix] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 200,

) -> Optional[Union[Any, LabelArray]]:
    """ Get Space Labels

     Returns a list of labels associated with a space. Can provide a prefix as well as other filters to
    select different types of labels.

    Args:
        space_key (str):
        prefix (Union[Unset, GetLabelsForSpacePrefix]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 200.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LabelArray]
     """


    return (await asyncio_detailed(
        space_key=space_key,
client=client,
prefix=prefix,
start=start,
limit=limit,

    )).parsed
