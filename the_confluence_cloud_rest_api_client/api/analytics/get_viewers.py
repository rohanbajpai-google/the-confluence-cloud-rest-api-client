from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.get_viewers_response_200 import GetViewersResponse200
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    content_id: str,
    *,
    from_date: Union[Unset, str] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["fromDate"] = from_date


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/analytics/content/{content_id}/viewers".format(content_id=content_id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, GetViewersResponse200]]:
    if response.status_code == 200:
        response_200 = GetViewersResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, GetViewersResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    content_id: str,
    *,
    client: AuthenticatedClient,
    from_date: Union[Unset, str] = UNSET,

) -> Response[Union[Any, GetViewersResponse200]]:
    """ Get viewers

     Get the total number of distinct viewers a piece of content has.

    Args:
        content_id (str):
        from_date (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GetViewersResponse200]]
     """


    kwargs = _get_kwargs(
        content_id=content_id,
from_date=from_date,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    content_id: str,
    *,
    client: AuthenticatedClient,
    from_date: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, GetViewersResponse200]]:
    """ Get viewers

     Get the total number of distinct viewers a piece of content has.

    Args:
        content_id (str):
        from_date (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GetViewersResponse200]
     """


    return sync_detailed(
        content_id=content_id,
client=client,
from_date=from_date,

    ).parsed

async def asyncio_detailed(
    content_id: str,
    *,
    client: AuthenticatedClient,
    from_date: Union[Unset, str] = UNSET,

) -> Response[Union[Any, GetViewersResponse200]]:
    """ Get viewers

     Get the total number of distinct viewers a piece of content has.

    Args:
        content_id (str):
        from_date (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GetViewersResponse200]]
     """


    kwargs = _get_kwargs(
        content_id=content_id,
from_date=from_date,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    content_id: str,
    *,
    client: AuthenticatedClient,
    from_date: Union[Unset, str] = UNSET,

) -> Optional[Union[Any, GetViewersResponse200]]:
    """ Get viewers

     Get the total number of distinct viewers a piece of content has.

    Args:
        content_id (str):
        from_date (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GetViewersResponse200]
     """


    return (await asyncio_detailed(
        content_id=content_id,
client=client,
from_date=from_date,

    )).parsed
