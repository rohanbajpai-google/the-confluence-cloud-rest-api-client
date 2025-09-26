from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.search_user_site_permission_type_filter import SearchUserSitePermissionTypeFilter
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    cql: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[str]] = UNSET,
    site_permission_type_filter: Union[Unset, SearchUserSitePermissionTypeFilter] = SearchUserSitePermissionTypeFilter.NONE,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["cql"] = cql

    params["start"] = start

    params["limit"] = limit

    json_expand: Union[Unset, list[str]] = UNSET
    if not isinstance(expand, Unset):
        json_expand = expand


    params["expand"] = json_expand

    json_site_permission_type_filter: Union[Unset, str] = UNSET
    if not isinstance(site_permission_type_filter, Unset):
        json_site_permission_type_filter = site_permission_type_filter.value

    params["sitePermissionTypeFilter"] = json_site_permission_type_filter


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/search/user",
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
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[str]] = UNSET,
    site_permission_type_filter: Union[Unset, SearchUserSitePermissionTypeFilter] = SearchUserSitePermissionTypeFilter.NONE,

) -> Response[Any]:
    """ Search users

     Searches for users using user-specific queries from the
    [Confluence Query Language (CQL)](https://developer.atlassian.com/cloud/confluence/advanced-
    searching-using-cql/).

    Note that CQL input queries submitted through the `/wiki/rest/api/search/user` endpoint only support
    user-specific fields like `user`, `user.fullname`, `user.accountid`, and `user.userkey`.

    Note that some user fields may be set to null depending on the user's privacy settings.
    These are: email, profilePicture, displayName, and timeZone.

    Args:
        cql (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[str]]):
        site_permission_type_filter (Union[Unset, SearchUserSitePermissionTypeFilter]):  Default:
            SearchUserSitePermissionTypeFilter.NONE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
start=start,
limit=limit,
expand=expand,
site_permission_type_filter=site_permission_type_filter,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    cql: str,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 25,
    expand: Union[Unset, list[str]] = UNSET,
    site_permission_type_filter: Union[Unset, SearchUserSitePermissionTypeFilter] = SearchUserSitePermissionTypeFilter.NONE,

) -> Response[Any]:
    """ Search users

     Searches for users using user-specific queries from the
    [Confluence Query Language (CQL)](https://developer.atlassian.com/cloud/confluence/advanced-
    searching-using-cql/).

    Note that CQL input queries submitted through the `/wiki/rest/api/search/user` endpoint only support
    user-specific fields like `user`, `user.fullname`, `user.accountid`, and `user.userkey`.

    Note that some user fields may be set to null depending on the user's privacy settings.
    These are: email, profilePicture, displayName, and timeZone.

    Args:
        cql (str):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 25.
        expand (Union[Unset, list[str]]):
        site_permission_type_filter (Union[Unset, SearchUserSitePermissionTypeFilter]):  Default:
            SearchUserSitePermissionTypeFilter.NONE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
     """


    kwargs = _get_kwargs(
        cql=cql,
start=start,
limit=limit,
expand=expand,
site_permission_type_filter=site_permission_type_filter,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

