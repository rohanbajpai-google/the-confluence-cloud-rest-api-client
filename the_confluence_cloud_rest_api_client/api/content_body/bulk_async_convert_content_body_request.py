from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.async_id import AsyncId
from ...models.bulk_content_body_conversion_input import BulkContentBodyConversionInput
from typing import cast



def _get_kwargs(
    *,
    body: BulkContentBodyConversionInput,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/contentbody/convert/async/bulk/tasks",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, list['AsyncId']]]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_async_id_array_item_data in (_response_200):
            componentsschemas_async_id_array_item = AsyncId.from_dict(componentsschemas_async_id_array_item_data)



            response_200.append(componentsschemas_async_id_array_item)

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, list['AsyncId']]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkContentBodyConversionInput,

) -> Response[Union[Any, list['AsyncId']]]:
    """ Create asynchronous content body conversion tasks in bulk

     Asynchronously converts content bodies from one format to another format in bulk. Use the Content
    body
    REST API to get the status of conversion tasks. Note that there is a maximum limit of 10 conversions
    per
    request to this endpoint.

    Supported conversions:

    - storage: editor, export_view, styled_view, view
    - editor: storage

    Once a conversion task is completed, it is available for polling for up to 5 minutes.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if the `spaceKeyContext` or
    `contentIdContext` are present.

    Args:
        body (BulkContentBodyConversionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AsyncId']]]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: BulkContentBodyConversionInput,

) -> Optional[Union[Any, list['AsyncId']]]:
    """ Create asynchronous content body conversion tasks in bulk

     Asynchronously converts content bodies from one format to another format in bulk. Use the Content
    body
    REST API to get the status of conversion tasks. Note that there is a maximum limit of 10 conversions
    per
    request to this endpoint.

    Supported conversions:

    - storage: editor, export_view, styled_view, view
    - editor: storage

    Once a conversion task is completed, it is available for polling for up to 5 minutes.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if the `spaceKeyContext` or
    `contentIdContext` are present.

    Args:
        body (BulkContentBodyConversionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AsyncId']]
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BulkContentBodyConversionInput,

) -> Response[Union[Any, list['AsyncId']]]:
    """ Create asynchronous content body conversion tasks in bulk

     Asynchronously converts content bodies from one format to another format in bulk. Use the Content
    body
    REST API to get the status of conversion tasks. Note that there is a maximum limit of 10 conversions
    per
    request to this endpoint.

    Supported conversions:

    - storage: editor, export_view, styled_view, view
    - editor: storage

    Once a conversion task is completed, it is available for polling for up to 5 minutes.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if the `spaceKeyContext` or
    `contentIdContext` are present.

    Args:
        body (BulkContentBodyConversionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AsyncId']]]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BulkContentBodyConversionInput,

) -> Optional[Union[Any, list['AsyncId']]]:
    """ Create asynchronous content body conversion tasks in bulk

     Asynchronously converts content bodies from one format to another format in bulk. Use the Content
    body
    REST API to get the status of conversion tasks. Note that there is a maximum limit of 10 conversions
    per
    request to this endpoint.

    Supported conversions:

    - storage: editor, export_view, styled_view, view
    - editor: storage

    Once a conversion task is completed, it is available for polling for up to 5 minutes.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'View' permission for the space, and permission to view the content if the `spaceKeyContext` or
    `contentIdContext` are present.

    Args:
        body (BulkContentBodyConversionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AsyncId']]
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
