from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_state_response import ContentStateResponse
from ...models.remove_content_state_status import RemoveContentStateStatus
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    *,
    status: Union[Unset, RemoveContentStateStatus] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: Union[Unset, str] = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/wiki/rest/api/content/{id}/state".format(id=id,),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, ContentStateResponse]]:
    if response.status_code == 200:
        response_200 = ContentStateResponse.from_dict(response.json())



        return response_200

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, ContentStateResponse]]:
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
    status: Union[Unset, RemoveContentStateStatus] = UNSET,

) -> Response[Union[Any, ContentStateResponse]]:
    """ Removes the content state of a content and publishes a new version.

     Removes the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new status.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (Union[Unset, RemoveContentStateStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    status: Union[Unset, RemoveContentStateStatus] = UNSET,

) -> Optional[Union[Any, ContentStateResponse]]:
    """ Removes the content state of a content and publishes a new version.

     Removes the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new status.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (Union[Unset, RemoveContentStateStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateResponse]
     """


    return sync_detailed(
        id=id,
client=client,
status=status,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    status: Union[Unset, RemoveContentStateStatus] = UNSET,

) -> Response[Union[Any, ContentStateResponse]]:
    """ Removes the content state of a content and publishes a new version.

     Removes the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new status.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (Union[Unset, RemoveContentStateStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
status=status,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    status: Union[Unset, RemoveContentStateStatus] = UNSET,

) -> Optional[Union[Any, ContentStateResponse]]:
    """ Removes the content state of a content and publishes a new version.

     Removes the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new status.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (Union[Unset, RemoveContentStateStatus]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateResponse]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
status=status,

    )).parsed
