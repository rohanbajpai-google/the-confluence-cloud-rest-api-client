from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.space_create import SpaceCreate
from typing import cast



def _get_kwargs(
    *,
    body: SpaceCreate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/space/_private",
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
    *,
    client: AuthenticatedClient,
    body: SpaceCreate,

) -> Response[Any]:
    """ Create private space

     Creates a new space that is only visible to the creator. This method is
    the same as the [Create space](#api-space-post) method with permissions
    set to the current user only. Note, currently you cannot set space
    labels when creating a space.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Create Space(s)' global permission.

    Args:
        body (SpaceCreate): This is the request object used when creating a new space.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SpaceCreate,

) -> Response[Any]:
    """ Create private space

     Creates a new space that is only visible to the creator. This method is
    the same as the [Create space](#api-space-post) method with permissions
    set to the current user only. Note, currently you cannot set space
    labels when creating a space.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Create Space(s)' global permission.

    Args:
        body (SpaceCreate): This is the request object used when creating a new space.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

