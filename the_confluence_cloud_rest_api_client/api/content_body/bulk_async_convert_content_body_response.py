from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.async_content_body import AsyncContentBody
from typing import cast



def _get_kwargs(
    *,
    ids: list[str],

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_ids = ids


    params["ids"] = json_ids


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/contentbody/convert/async/bulk/tasks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, list['AsyncContentBody']]]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_async_content_body_array_item_data in (_response_200):
            componentsschemas_async_content_body_array_item = AsyncContentBody.from_dict(componentsschemas_async_content_body_array_item_data)



            response_200.append(componentsschemas_async_content_body_array_item)

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, list['AsyncContentBody']]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str],

) -> Response[Union[Any, list['AsyncContentBody']]]:
    """ Get asynchronous content body conversion task result in bulk

     Returns the content body for the corresponding `asyncId` of a completed conversion task. If
    the task is not completed, the task status is returned instead.

    Once a conversion task is completed, the result can be obtained for up to 5 minutes, or
    until an identical conversion request is made again with the `allowCache` parameter set to
    false.

    Note that there is a maximum limit of 50 task results per request to this endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        ids (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AsyncContentBody']]]
     """


    kwargs = _get_kwargs(
        ids=ids,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    ids: list[str],

) -> Optional[Union[Any, list['AsyncContentBody']]]:
    """ Get asynchronous content body conversion task result in bulk

     Returns the content body for the corresponding `asyncId` of a completed conversion task. If
    the task is not completed, the task status is returned instead.

    Once a conversion task is completed, the result can be obtained for up to 5 minutes, or
    until an identical conversion request is made again with the `allowCache` parameter set to
    false.

    Note that there is a maximum limit of 50 task results per request to this endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        ids (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AsyncContentBody']]
     """


    return sync_detailed(
        client=client,
ids=ids,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    ids: list[str],

) -> Response[Union[Any, list['AsyncContentBody']]]:
    """ Get asynchronous content body conversion task result in bulk

     Returns the content body for the corresponding `asyncId` of a completed conversion task. If
    the task is not completed, the task status is returned instead.

    Once a conversion task is completed, the result can be obtained for up to 5 minutes, or
    until an identical conversion request is made again with the `allowCache` parameter set to
    false.

    Note that there is a maximum limit of 50 task results per request to this endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        ids (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AsyncContentBody']]]
     """


    kwargs = _get_kwargs(
        ids=ids,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    ids: list[str],

) -> Optional[Union[Any, list['AsyncContentBody']]]:
    """ Get asynchronous content body conversion task result in bulk

     Returns the content body for the corresponding `asyncId` of a completed conversion task. If
    the task is not completed, the task status is returned instead.

    Once a conversion task is completed, the result can be obtained for up to 5 minutes, or
    until an identical conversion request is made again with the `allowCache` parameter set to
    false.

    Note that there is a maximum limit of 50 task results per request to this endpoint.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        ids (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AsyncContentBody']]
     """


    return (await asyncio_detailed(
        client=client,
ids=ids,

    )).parsed
