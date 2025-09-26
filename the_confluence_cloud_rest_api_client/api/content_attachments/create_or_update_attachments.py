from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_or_update_attachments_body import CreateOrUpdateAttachmentsBody
from ...models.create_or_update_attachments_status import CreateOrUpdateAttachmentsStatus
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    id: str,
    *,
    body: CreateOrUpdateAttachmentsBody,
    status: Union[Unset, CreateOrUpdateAttachmentsStatus] = CreateOrUpdateAttachmentsStatus.CURRENT,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    params: dict[str, Any] = {}

    json_status: Union[Unset, str] = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/wiki/rest/api/content/{id}/child/attachment".format(id=id,),
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()



    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 403:
        return None

    if response.status_code == 404:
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
    *,
    client: AuthenticatedClient,
    body: CreateOrUpdateAttachmentsBody,
    status: Union[Unset, CreateOrUpdateAttachmentsStatus] = CreateOrUpdateAttachmentsStatus.CURRENT,

) -> Response[Any]:
    r""" Create or update attachment

     Adds an attachment to a piece of content. If the attachment already exists
    for the content, then the attachment is updated (i.e. a new version of the
    attachment is created).

    Note, you must set a `X-Atlassian-Token: nocheck` header on the request
    for this method, otherwise it will be blocked. This protects against XSRF
    attacks, which is necessary as this method accepts multipart/form-data.

    The media type 'multipart/form-data' is defined in [RFC 7578](https://www.ietf.org/rfc/rfc7578.txt).
    Most client libraries have classes that make it easier to implement
    multipart posts, like the [MultipartEntityBuilder](https://hc.apache.org/httpcomponents-
    client-5.1.x/current/httpclient5/apidocs/)
    Java class provided by Apache HTTP Components.

    Note, according to [RFC 7578](https://tools.ietf.org/html/rfc7578#section-4.5),
    in the case where the form data is text,
    the charset parameter for the \"text/plain\" Content-Type may be used to
    indicate the character encoding used in that part. In the case of this
    API endpoint, the `comment` body parameter should be sent with `type=text/plain`
    and `charset=utf-8` values. This will force the charset to be UTF-8.

    Example: This curl command attaches a file ('example.txt') to a piece of
    content (id='123') with a comment and `minorEdits`=true. If the 'example.txt'
    file already exists, it will update it with a new version of the attachment.

    ``` bash
    curl -D- \
      -u admin:admin \
      -X PUT \
      -H 'X-Atlassian-Token: nocheck' \
      -F 'file=@\"example.txt\"' \
      -F 'minorEdit=\"true\"' \
      -F 'comment=\"Example attachment comment\"; type=text/plain; charset=utf-8' \
      http://myhost/rest/api/content/123/child/attachment
    ```
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        status (Union[Unset, CreateOrUpdateAttachmentsStatus]):  Default:
            CreateOrUpdateAttachmentsStatus.CURRENT.
        body (CreateOrUpdateAttachmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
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


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: CreateOrUpdateAttachmentsBody,
    status: Union[Unset, CreateOrUpdateAttachmentsStatus] = CreateOrUpdateAttachmentsStatus.CURRENT,

) -> Response[Any]:
    r""" Create or update attachment

     Adds an attachment to a piece of content. If the attachment already exists
    for the content, then the attachment is updated (i.e. a new version of the
    attachment is created).

    Note, you must set a `X-Atlassian-Token: nocheck` header on the request
    for this method, otherwise it will be blocked. This protects against XSRF
    attacks, which is necessary as this method accepts multipart/form-data.

    The media type 'multipart/form-data' is defined in [RFC 7578](https://www.ietf.org/rfc/rfc7578.txt).
    Most client libraries have classes that make it easier to implement
    multipart posts, like the [MultipartEntityBuilder](https://hc.apache.org/httpcomponents-
    client-5.1.x/current/httpclient5/apidocs/)
    Java class provided by Apache HTTP Components.

    Note, according to [RFC 7578](https://tools.ietf.org/html/rfc7578#section-4.5),
    in the case where the form data is text,
    the charset parameter for the \"text/plain\" Content-Type may be used to
    indicate the character encoding used in that part. In the case of this
    API endpoint, the `comment` body parameter should be sent with `type=text/plain`
    and `charset=utf-8` values. This will force the charset to be UTF-8.

    Example: This curl command attaches a file ('example.txt') to a piece of
    content (id='123') with a comment and `minorEdits`=true. If the 'example.txt'
    file already exists, it will update it with a new version of the attachment.

    ``` bash
    curl -D- \
      -u admin:admin \
      -X PUT \
      -H 'X-Atlassian-Token: nocheck' \
      -F 'file=@\"example.txt\"' \
      -F 'minorEdit=\"true\"' \
      -F 'comment=\"Example attachment comment\"; type=text/plain; charset=utf-8' \
      http://myhost/rest/api/content/123/child/attachment
    ```
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        status (Union[Unset, CreateOrUpdateAttachmentsStatus]):  Default:
            CreateOrUpdateAttachmentsStatus.CURRENT.
        body (CreateOrUpdateAttachmentsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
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

