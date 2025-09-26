from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.content_blueprint_draft import ContentBlueprintDraft
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    draft_id: str,
    *,
    body: ContentBlueprintDraft,
    status: Union[Unset, str] = 'draft',
    expand: Union[Unset, list[str]] = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    params["status"] = status

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/content/blueprint/instance/{draft_id}".format(draft_id=draft_id,),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
        return None

    if response.status_code == 409:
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
    draft_id: str,
    *,
    client: AuthenticatedClient,
    body: ContentBlueprintDraft,
    status: Union[Unset, str] = 'draft',
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    """ Publish legacy draft

     Publishes a legacy draft of a page created from a blueprint. Legacy drafts
    will eventually be removed in favor of shared drafts. For now, this method
    works the same as [Publish shared draft](#api-content-blueprint-instance-draftId-put).

    By default, the following objects are expanded: `body.storage`, `history`, `space`, `version`,
    `ancestors`.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the draft and 'Add' permission for the space that
    the content will be created in.

    Args:
        draft_id (str):
        status (Union[Unset, str]):  Default: 'draft'.
        expand (Union[Unset, list[str]]):
        body (ContentBlueprintDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        draft_id=draft_id,
body=body,
status=status,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    draft_id: str,
    *,
    client: AuthenticatedClient,
    body: ContentBlueprintDraft,
    status: Union[Unset, str] = 'draft',
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    """ Publish legacy draft

     Publishes a legacy draft of a page created from a blueprint. Legacy drafts
    will eventually be removed in favor of shared drafts. For now, this method
    works the same as [Publish shared draft](#api-content-blueprint-instance-draftId-put).

    By default, the following objects are expanded: `body.storage`, `history`, `space`, `version`,
    `ancestors`.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the draft and 'Add' permission for the space that
    the content will be created in.

    Args:
        draft_id (str):
        status (Union[Unset, str]):  Default: 'draft'.
        expand (Union[Unset, list[str]]):
        body (ContentBlueprintDraft):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        draft_id=draft_id,
body=body,
status=status,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

