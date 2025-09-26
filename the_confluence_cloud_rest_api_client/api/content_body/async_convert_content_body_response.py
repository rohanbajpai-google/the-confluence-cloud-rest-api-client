from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.async_content_body import AsyncContentBody
from typing import cast



def _get_kwargs(
    id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/contentbody/convert/async/{id}".format(id=id,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, AsyncContentBody]]:
    if response.status_code == 200:
        response_200 = AsyncContentBody.from_dict(response.json())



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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, AsyncContentBody]]:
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

) -> Response[Union[Any, AsyncContentBody]]:
    """ Get asynchronously converted content body from the id or the current status of the task.

     Returns the asynchronous content body for the corresponding id if the task is complete
    or returns the status of the task.

    After the task is completed, the result can be obtained for 5 minutes, or until an identical
    conversion request is made again,
    with allowCache query param set to false.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncContentBody]]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, AsyncContentBody]]:
    """ Get asynchronously converted content body from the id or the current status of the task.

     Returns the asynchronous content body for the corresponding id if the task is complete
    or returns the status of the task.

    After the task is completed, the result can be obtained for 5 minutes, or until an identical
    conversion request is made again,
    with allowCache query param set to false.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncContentBody]
     """


    return sync_detailed(
        id=id,
client=client,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, AsyncContentBody]]:
    """ Get asynchronously converted content body from the id or the current status of the task.

     Returns the asynchronous content body for the corresponding id if the task is complete
    or returns the status of the task.

    After the task is completed, the result can be obtained for 5 minutes, or until an identical
    conversion request is made again,
    with allowCache query param set to false.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AsyncContentBody]]
     """


    kwargs = _get_kwargs(
        id=id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, AsyncContentBody]]:
    """ Get asynchronously converted content body from the id or the current status of the task.

     Returns the asynchronous content body for the corresponding id if the task is complete
    or returns the status of the task.

    After the task is completed, the result can be obtained for 5 minutes, or until an identical
    conversion request is made again,
    with allowCache query param set to false.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    If request specifies 'contentIdContext', 'View' permission for the space, and permission to view the
    content.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AsyncContentBody]
     """


    return (await asyncio_detailed(
        id=id,
client=client,

    )).parsed
