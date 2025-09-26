from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_state_response import ContentStateResponse
from ...models.content_state_rest_input import ContentStateRestInput
from ...models.set_content_state_status import SetContentStateStatus
from typing import cast



def _get_kwargs(
    id: str,
    *,
    body: ContentStateRestInput,
    status: SetContentStateStatus,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    json_status = status.value
    params["status"] = json_status


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/wiki/rest/api/content/{id}/state".format(id=id,),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, ContentStateResponse]]:
    if response.status_code == 200:
        response_200 = ContentStateResponse.from_dict(response.json())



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
    body: ContentStateRestInput,
    status: SetContentStateStatus,

) -> Response[Union[Any, ContentStateResponse]]:
    """ Set the content state of a content and publishes a new version of the content.

     Sets the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new state.

    You may pass in either an id of a state, or the name and color of a desired new state.
    If all 3 are passed in, id will be used.
    If the name and color passed in already exist under the current user's existing custom states, the
    existing state will be reused.
    If custom states are disabled in the space of the content (which can be determined by getting the
    content state space settings of the content's space)
    then this set will fail.

    You may not remove a content state via this PUT request. You must use the DELETE method. A specified
    state is required in the body of this request.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (SetContentStateStatus):
        body (ContentStateRestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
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
    body: ContentStateRestInput,
    status: SetContentStateStatus,

) -> Optional[Union[Any, ContentStateResponse]]:
    """ Set the content state of a content and publishes a new version of the content.

     Sets the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new state.

    You may pass in either an id of a state, or the name and color of a desired new state.
    If all 3 are passed in, id will be used.
    If the name and color passed in already exist under the current user's existing custom states, the
    existing state will be reused.
    If custom states are disabled in the space of the content (which can be determined by getting the
    content state space settings of the content's space)
    then this set will fail.

    You may not remove a content state via this PUT request. You must use the DELETE method. A specified
    state is required in the body of this request.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (SetContentStateStatus):
        body (ContentStateRestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateResponse]
     """


    return sync_detailed(
        id=id,
client=client,
body=body,
status=status,

    ).parsed

async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ContentStateRestInput,
    status: SetContentStateStatus,

) -> Response[Union[Any, ContentStateResponse]]:
    """ Set the content state of a content and publishes a new version of the content.

     Sets the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new state.

    You may pass in either an id of a state, or the name and color of a desired new state.
    If all 3 are passed in, id will be used.
    If the name and color passed in already exist under the current user's existing custom states, the
    existing state will be reused.
    If custom states are disabled in the space of the content (which can be determined by getting the
    content state space settings of the content's space)
    then this set will fail.

    You may not remove a content state via this PUT request. You must use the DELETE method. A specified
    state is required in the body of this request.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (SetContentStateStatus):
        body (ContentStateRestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, ContentStateResponse]]
     """


    kwargs = _get_kwargs(
        id=id,
body=body,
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
    body: ContentStateRestInput,
    status: SetContentStateStatus,

) -> Optional[Union[Any, ContentStateResponse]]:
    """ Set the content state of a content and publishes a new version of the content.

     Sets the content state of the content specified and creates a new version
    (publishes the content without changing the body) of the content with the new state.

    You may pass in either an id of a state, or the name and color of a desired new state.
    If all 3 are passed in, id will be used.
    If the name and color passed in already exist under the current user's existing custom states, the
    existing state will be reused.
    If custom states are disabled in the space of the content (which can be determined by getting the
    content state space settings of the content's space)
    then this set will fail.

    You may not remove a content state via this PUT request. You must use the DELETE method. A specified
    state is required in the body of this request.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to edit the content.

    Args:
        id (str):
        status (SetContentStateStatus):
        body (ContentStateRestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, ContentStateResponse]
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,
status=status,

    )).parsed
