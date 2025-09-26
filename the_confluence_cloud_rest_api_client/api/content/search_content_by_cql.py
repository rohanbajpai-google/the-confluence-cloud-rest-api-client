from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    cql: str,
    cqlcontext: Union[Unset, str] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["cql"] = cql

    params["cqlcontext"] = cqlcontext

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    params["cursor"] = cursor

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/content/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
        return None

    if response.status_code == 401:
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
    *,
    client: AuthenticatedClient,
    cql: str,
    cqlcontext: Union[Unset, str] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    r""" Search content by CQL

     Returns the list of content that matches a Confluence Query Language
    (CQL) query. For information on CQL, see:
    [Advanced searching using CQL](https://developer.atlassian.com/cloud/confluence/advanced-searching-
    using-cql/).

    Example initial call:
    ```
    /wiki/rest/api/content/search?cql=type=page&limit=25
    ```

    Example response:
    ```
    {
      \"results\": [
        { ... },
        { ... },
        ...
        { ... }
      ],
      \"limit\": 25,
      \"size\": 25,
      ...
      \"_links\": {
        \"base\": \"<url>\",
        \"context\": \"<url>\",
        \"next\": \"/rest/api/content/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg\",
        \"self\": \"<url>\"
      }
    }
    ```

    When additional results are available, returns `next` and `prev` URLs to retrieve them in subsequent
    calls. The URLs each contain a cursor that points to the appropriate set of results. Use `limit` to
    specify the number of results returned in each call.
    Example subsequent call (taken from example response):
    ```
    /wiki/rest/api/content/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg
    ```
    The response to this will have a `prev` URL similar to the `next` in the example response.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).
    Only content that the user has permission to view will be returned.

    Args:
        cql (str):
        cqlcontext (Union[Unset, str]):
        expand (Union[Unset, list[str]]):
        cursor (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
cqlcontext=cqlcontext,
expand=expand,
cursor=cursor,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    cql: str,
    cqlcontext: Union[Unset, str] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,
    cursor: Union[Unset, str] = UNSET,
    limit: Union[Unset, int] = 25,

) -> Response[Any]:
    r""" Search content by CQL

     Returns the list of content that matches a Confluence Query Language
    (CQL) query. For information on CQL, see:
    [Advanced searching using CQL](https://developer.atlassian.com/cloud/confluence/advanced-searching-
    using-cql/).

    Example initial call:
    ```
    /wiki/rest/api/content/search?cql=type=page&limit=25
    ```

    Example response:
    ```
    {
      \"results\": [
        { ... },
        { ... },
        ...
        { ... }
      ],
      \"limit\": 25,
      \"size\": 25,
      ...
      \"_links\": {
        \"base\": \"<url>\",
        \"context\": \"<url>\",
        \"next\": \"/rest/api/content/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg\",
        \"self\": \"<url>\"
      }
    }
    ```

    When additional results are available, returns `next` and `prev` URLs to retrieve them in subsequent
    calls. The URLs each contain a cursor that points to the appropriate set of results. Use `limit` to
    specify the number of results returned in each call.
    Example subsequent call (taken from example response):
    ```
    /wiki/rest/api/content/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg
    ```
    The response to this will have a `prev` URL similar to the `next` in the example response.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).
    Only content that the user has permission to view will be returned.

    Args:
        cql (str):
        cqlcontext (Union[Unset, str]):
        expand (Union[Unset, list[str]]):
        cursor (Union[Unset, str]):
        limit (Union[Unset, int]):  Default: 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
cqlcontext=cqlcontext,
expand=expand,
cursor=cursor,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

