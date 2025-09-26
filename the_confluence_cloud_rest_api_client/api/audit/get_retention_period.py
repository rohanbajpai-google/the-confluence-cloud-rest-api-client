from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.retention_period import RetentionPeriod
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/audit/retention",
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, RetentionPeriod]]:
    if response.status_code == 200:
        response_200 = RetentionPeriod.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, RetentionPeriod]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, RetentionPeriod]]:
    """ Get retention period

     Returns the retention period for records in the audit log. The retention
    period is how long an audit record is kept for, from creation date until
    it is deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, RetentionPeriod]]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, RetentionPeriod]]:
    """ Get retention period

     Returns the retention period for records in the audit log. The retention
    period is how long an audit record is kept for, from creation date until
    it is deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, RetentionPeriod]
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Union[Any, RetentionPeriod]]:
    """ Get retention period

     Returns the retention period for records in the audit log. The retention
    period is how long an audit record is kept for, from creation date until
    it is deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, RetentionPeriod]]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Optional[Union[Any, RetentionPeriod]]:
    """ Get retention period

     Returns the retention period for records in the audit log. The retention
    period is how long an audit record is kept for, from creation date until
    it is deleted.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, RetentionPeriod]
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
