from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.search_by_cql_excerpt import SearchByCQLExcerpt
from ...models.search_by_cql_site_permission_type_filter import SearchByCQLSitePermissionTypeFilter
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    cql: str,
    cqlcontext: Union[Unset, str] = UNSET,
    cursor: Union[Unset, str] = UNSET,
    next_: Union[Unset, bool] = False,
    prev: Union[Unset, bool] = False,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = 0,
    include_archived_spaces: Union[Unset, bool] = False,
    exclude_current_spaces: Union[Unset, bool] = False,
    excerpt: Union[Unset, SearchByCQLExcerpt] = SearchByCQLExcerpt.HIGHLIGHT,
    site_permission_type_filter: Union[Unset, SearchByCQLSitePermissionTypeFilter] = SearchByCQLSitePermissionTypeFilter.NONE,
    field_: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["cql"] = cql

    params["cqlcontext"] = cqlcontext

    params["cursor"] = cursor

    params["next"] = next_

    params["prev"] = prev

    params["limit"] = limit

    params["start"] = start

    params["includeArchivedSpaces"] = include_archived_spaces

    params["excludeCurrentSpaces"] = exclude_current_spaces

    json_excerpt: Union[Unset, str] = UNSET
    if not isinstance(excerpt, Unset):
        json_excerpt = excerpt.value

    params["excerpt"] = json_excerpt

    json_site_permission_type_filter: Union[Unset, str] = UNSET
    if not isinstance(site_permission_type_filter, Unset):
        json_site_permission_type_filter = site_permission_type_filter.value

    params["sitePermissionTypeFilter"] = json_site_permission_type_filter

    params["_"] = field_

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Any]:
    if response.status_code == 400:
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
    *,
    client: AuthenticatedClient,
    cql: str,
    cqlcontext: Union[Unset, str] = UNSET,
    cursor: Union[Unset, str] = UNSET,
    next_: Union[Unset, bool] = False,
    prev: Union[Unset, bool] = False,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = 0,
    include_archived_spaces: Union[Unset, bool] = False,
    exclude_current_spaces: Union[Unset, bool] = False,
    excerpt: Union[Unset, SearchByCQLExcerpt] = SearchByCQLExcerpt.HIGHLIGHT,
    site_permission_type_filter: Union[Unset, SearchByCQLSitePermissionTypeFilter] = SearchByCQLSitePermissionTypeFilter.NONE,
    field_: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    r""" Search content

     Searches for content using the
    [Confluence Query Language (CQL)](https://developer.atlassian.com/cloud/confluence/advanced-
    searching-using-cql/).

    **Note that CQL input queries submitted through the `/wiki/rest/api/search` endpoint no longer
    support user-specific fields like `user`, `user.fullname`, `user.accountid`, and `user.userkey`.**
    See this [deprecation notice](https://developer.atlassian.com/cloud/confluence/deprecation-notice-
    search-api/) for more details.

    Example initial call:
    ```
    /wiki/rest/api/search?cql=type=page&limit=25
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
        \"next\": \"/rest/api/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg\",
        \"self\": \"<url>\"
      }
    }
    ```

    When additional results are available, returns `next` and `prev` URLs to retrieve them in subsequent
    calls. The URLs each contain a cursor that points to the appropriate set of results. Use `limit` to
    specify the number of results returned in each call.

    Example subsequent call (taken from example response):
    ```
    /wiki/rest/api/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg
    ```
    The response to this will have a `prev` URL similar to the `next` in the example response.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the entities. Note, only entities that the user has
    permission to view will be returned.

    Args:
        cql (str):
        cqlcontext (Union[Unset, str]):
        cursor (Union[Unset, str]):
        next_ (Union[Unset, bool]):  Default: False.
        prev (Union[Unset, bool]):  Default: False.
        limit (Union[Unset, int]):  Default: 25.
        start (Union[Unset, int]):  Default: 0.
        include_archived_spaces (Union[Unset, bool]):  Default: False.
        exclude_current_spaces (Union[Unset, bool]):  Default: False.
        excerpt (Union[Unset, SearchByCQLExcerpt]):  Default: SearchByCQLExcerpt.HIGHLIGHT.
        site_permission_type_filter (Union[Unset, SearchByCQLSitePermissionTypeFilter]):  Default:
            SearchByCQLSitePermissionTypeFilter.NONE.
        field_ (Union[Unset, int]):
        expand (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
cqlcontext=cqlcontext,
cursor=cursor,
next_=next_,
prev=prev,
limit=limit,
start=start,
include_archived_spaces=include_archived_spaces,
exclude_current_spaces=exclude_current_spaces,
excerpt=excerpt,
site_permission_type_filter=site_permission_type_filter,
field_=field_,
expand=expand,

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
    cursor: Union[Unset, str] = UNSET,
    next_: Union[Unset, bool] = False,
    prev: Union[Unset, bool] = False,
    limit: Union[Unset, int] = 25,
    start: Union[Unset, int] = 0,
    include_archived_spaces: Union[Unset, bool] = False,
    exclude_current_spaces: Union[Unset, bool] = False,
    excerpt: Union[Unset, SearchByCQLExcerpt] = SearchByCQLExcerpt.HIGHLIGHT,
    site_permission_type_filter: Union[Unset, SearchByCQLSitePermissionTypeFilter] = SearchByCQLSitePermissionTypeFilter.NONE,
    field_: Union[Unset, int] = UNSET,
    expand: Union[Unset, list[str]] = UNSET,

) -> Response[Any]:
    r""" Search content

     Searches for content using the
    [Confluence Query Language (CQL)](https://developer.atlassian.com/cloud/confluence/advanced-
    searching-using-cql/).

    **Note that CQL input queries submitted through the `/wiki/rest/api/search` endpoint no longer
    support user-specific fields like `user`, `user.fullname`, `user.accountid`, and `user.userkey`.**
    See this [deprecation notice](https://developer.atlassian.com/cloud/confluence/deprecation-notice-
    search-api/) for more details.

    Example initial call:
    ```
    /wiki/rest/api/search?cql=type=page&limit=25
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
        \"next\": \"/rest/api/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg\",
        \"self\": \"<url>\"
      }
    }
    ```

    When additional results are available, returns `next` and `prev` URLs to retrieve them in subsequent
    calls. The URLs each contain a cursor that points to the appropriate set of results. Use `limit` to
    specify the number of results returned in each call.

    Example subsequent call (taken from example response):
    ```
    /wiki/rest/api/search?cql=type=page&limit=25&cursor=raNDoMsTRiNg
    ```
    The response to this will have a `prev` URL similar to the `next` in the example response.

    If the expand query parameter is used with the `body.export_view` and/or `body.styled_view`
    properties, then the query limit parameter will be restricted to a maximum value of 25.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to view the entities. Note, only entities that the user has
    permission to view will be returned.

    Args:
        cql (str):
        cqlcontext (Union[Unset, str]):
        cursor (Union[Unset, str]):
        next_ (Union[Unset, bool]):  Default: False.
        prev (Union[Unset, bool]):  Default: False.
        limit (Union[Unset, int]):  Default: 25.
        start (Union[Unset, int]):  Default: 0.
        include_archived_spaces (Union[Unset, bool]):  Default: False.
        exclude_current_spaces (Union[Unset, bool]):  Default: False.
        excerpt (Union[Unset, SearchByCQLExcerpt]):  Default: SearchByCQLExcerpt.HIGHLIGHT.
        site_permission_type_filter (Union[Unset, SearchByCQLSitePermissionTypeFilter]):  Default:
            SearchByCQLSitePermissionTypeFilter.NONE.
        field_ (Union[Unset, int]):
        expand (Union[Unset, list[str]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
cqlcontext=cqlcontext,
cursor=cursor,
next_=next_,
prev=prev,
limit=limit,
start=start,
include_archived_spaces=include_archived_spaces,
exclude_current_spaces=exclude_current_spaces,
excerpt=excerpt,
site_permission_type_filter=site_permission_type_filter,
field_=field_,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

