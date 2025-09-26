from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors




def _get_kwargs(
    content_template_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/wiki/rest/api/template/{content_template_id}".format(content_template_id=content_template_id,),
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 204:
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
    content_template_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Any]:
    """ Remove template

     Deletes a template. This results in different actions depending on the
    type of template:

    - If the template is a content template, it is deleted.
    - If the template is a modified space-level blueprint template, it reverts
    to the template inherited from the global-level blueprint template.
    - If the template is a modified global-level blueprint template, it reverts
    to the default global-level blueprint template.

     Note, unmodified blueprint templates cannot be deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
            'Admin' permission for the space to delete a space template or 'Confluence Administrator'
            global permission to delete a global template.

    Args:
        content_template_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        content_template_id=content_template_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    content_template_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Any]:
    """ Remove template

     Deletes a template. This results in different actions depending on the
    type of template:

    - If the template is a content template, it is deleted.
    - If the template is a modified space-level blueprint template, it reverts
    to the template inherited from the global-level blueprint template.
    - If the template is a modified global-level blueprint template, it reverts
    to the default global-level blueprint template.

     Note, unmodified blueprint templates cannot be deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
            'Admin' permission for the space to delete a space template or 'Confluence Administrator'
            global permission to delete a global template.

    Args:
        content_template_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        content_template_id=content_template_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

