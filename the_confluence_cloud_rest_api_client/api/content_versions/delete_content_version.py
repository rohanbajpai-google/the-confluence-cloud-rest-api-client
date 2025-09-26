from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors




def _get_kwargs(
    id: str,
    version_number: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/wiki/rest/api/content/{id}/version/{version_number}".format(id=id,version_number=version_number,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 204:
        return None

    if response.status_code == 400:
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
    id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,

) -> Response[Any]:
    """ Delete content version

     Delete a historical version. This does not delete the changes made to the
    content in that version, rather the changes for the deleted version are
    rolled up into the next version. Note, you cannot delete the current version.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        version_number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
version_number=version_number,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,

) -> Response[Any]:
    """ Delete content version

     Delete a historical version. This does not delete the changes made to the
    content in that version, rather the changes for the deleted version are
    rolled up into the next version. Note, you cannot delete the current version.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        version_number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
version_number=version_number,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

