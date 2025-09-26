from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.update_attachment_data_body import UpdateAttachmentDataBody
from typing import cast



def _get_kwargs(
    id: str,
    attachment_id: str,
    *,
    body: UpdateAttachmentDataBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wiki/rest/api/content/{id}/child/attachment/{attachment_id}/data".format(id=id,attachment_id=attachment_id,),
    }

    _kwargs["files"] = body.to_multipart()



    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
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
    attachment_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAttachmentDataBody,

) -> Response[Any]:
    r""" Update attachment data

     Updates the binary data of an attachment, given the attachment ID, and
    optionally the comment and the minor edit field.

    This method is essentially the same as [Create or update attachments](#api-content-id-child-
    attachment-put),
    except that it matches the attachment ID rather than the name.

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

    Example: This curl command updates an attachment (id='att456') that is attached
    to a piece of content (id='123') with a comment and `minorEdits`=true.

    ``` bash
    curl -D- \
      -u admin:admin \
      -X POST \
      -H 'X-Atlassian-Token: nocheck' \
      -F 'file=@\"example.txt\"' \
      -F 'minorEdit=\"true\"' \
      -F 'comment=\"Example attachment comment\"; type=text/plain; charset=utf-8' \
      http://myhost/rest/api/content/123/child/attachment/att456/data
    ```
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        attachment_id (str):
        body (UpdateAttachmentDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
attachment_id=attachment_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    attachment_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateAttachmentDataBody,

) -> Response[Any]:
    r""" Update attachment data

     Updates the binary data of an attachment, given the attachment ID, and
    optionally the comment and the minor edit field.

    This method is essentially the same as [Create or update attachments](#api-content-id-child-
    attachment-put),
    except that it matches the attachment ID rather than the name.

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

    Example: This curl command updates an attachment (id='att456') that is attached
    to a piece of content (id='123') with a comment and `minorEdits`=true.

    ``` bash
    curl -D- \
      -u admin:admin \
      -X POST \
      -H 'X-Atlassian-Token: nocheck' \
      -F 'file=@\"example.txt\"' \
      -F 'minorEdit=\"true\"' \
      -F 'comment=\"Example attachment comment\"; type=text/plain; charset=utf-8' \
      http://myhost/rest/api/content/123/child/attachment/att456/data
    ```
    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to update the content.

    Args:
        id (str):
        attachment_id (str):
        body (UpdateAttachmentDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        id=id,
attachment_id=attachment_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

