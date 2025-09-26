from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.copy_page_hierarchy_request import CopyPageHierarchyRequest
from ...models.long_task import LongTask
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: CopyPageHierarchyRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/content/{id}/pagehierarchy/copy".format(id=id,),
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, LongTask]]:
    if response.status_code == 202:
        response_202 = LongTask.from_dict(response.json())



        return response_202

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


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, LongTask]]:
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
    body: CopyPageHierarchyRequest,

) -> Response[Union[Any, LongTask]]:
    r""" Copy page hierarchy

     Copy page hierarchy allows the copying of an entire hierarchy of pages and their associated
    properties, permissions and attachments.
     The id path parameter refers to the content id of the page to copy, and the new parent of this
    copied page is defined using the destinationPageId in the request body.
     The titleOptions object defines the rules of renaming page titles during the copy;
     for example, search and replace can be used in conjunction to rewrite the copied page titles.

     Response example:
     <pre><code>
     {
          \"id\" : \"1180606\",
          \"links\" : {
               \"status\" : \"/rest/api/longtask/1180606\"
          }
     }
     </code></pre>
     Use the /longtask/<taskId> REST API to get the copy task status.

    Args:
        id (str):
        body (CopyPageHierarchyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LongTask]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: CopyPageHierarchyRequest,

) -> Optional[Union[Any, LongTask]]:
    r""" Copy page hierarchy

     Copy page hierarchy allows the copying of an entire hierarchy of pages and their associated
    properties, permissions and attachments.
     The id path parameter refers to the content id of the page to copy, and the new parent of this
    copied page is defined using the destinationPageId in the request body.
     The titleOptions object defines the rules of renaming page titles during the copy;
     for example, search and replace can be used in conjunction to rewrite the copied page titles.

     Response example:
     <pre><code>
     {
          \"id\" : \"1180606\",
          \"links\" : {
               \"status\" : \"/rest/api/longtask/1180606\"
          }
     }
     </code></pre>
     Use the /longtask/<taskId> REST API to get the copy task status.

    Args:
        id (str):
        body (CopyPageHierarchyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LongTask]
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: CopyPageHierarchyRequest,

) -> Response[Union[Any, LongTask]]:
    r""" Copy page hierarchy

     Copy page hierarchy allows the copying of an entire hierarchy of pages and their associated
    properties, permissions and attachments.
     The id path parameter refers to the content id of the page to copy, and the new parent of this
    copied page is defined using the destinationPageId in the request body.
     The titleOptions object defines the rules of renaming page titles during the copy;
     for example, search and replace can be used in conjunction to rewrite the copied page titles.

     Response example:
     <pre><code>
     {
          \"id\" : \"1180606\",
          \"links\" : {
               \"status\" : \"/rest/api/longtask/1180606\"
          }
     }
     </code></pre>
     Use the /longtask/<taskId> REST API to get the copy task status.

    Args:
        id (str):
        body (CopyPageHierarchyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, LongTask]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: CopyPageHierarchyRequest,

) -> Optional[Union[Any, LongTask]]:
    r""" Copy page hierarchy

     Copy page hierarchy allows the copying of an entire hierarchy of pages and their associated
    properties, permissions and attachments.
     The id path parameter refers to the content id of the page to copy, and the new parent of this
    copied page is defined using the destinationPageId in the request body.
     The titleOptions object defines the rules of renaming page titles during the copy;
     for example, search and replace can be used in conjunction to rewrite the copied page titles.

     Response example:
     <pre><code>
     {
          \"id\" : \"1180606\",
          \"links\" : {
               \"status\" : \"/rest/api/longtask/1180606\"
          }
     }
     </code></pre>
     Use the /longtask/<taskId> REST API to get the copy task status.

    Args:
        id (str):
        body (CopyPageHierarchyRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, LongTask]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
