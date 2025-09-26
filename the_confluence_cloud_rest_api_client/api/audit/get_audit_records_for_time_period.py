from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.audit_record_array import AuditRecordArray
from ...models.get_audit_records_for_time_period_units import GetAuditRecordsForTimePeriodUnits
from ...types import UNSET, Unset
from typing import cast
from typing import Union



def _get_kwargs(
    *,
    number: Union[Unset, int] = 3,
    units: Union[Unset, GetAuditRecordsForTimePeriodUnits] = GetAuditRecordsForTimePeriodUnits.MONTHS,
    search_string: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 1000,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["number"] = number

    json_units: Union[Unset, str] = UNSET
    if not isinstance(units, Unset):
        json_units = units.value

    params["units"] = json_units

    params["searchString"] = search_string

    params["start"] = start

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/audit/since",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, AuditRecordArray]]:
    if response.status_code == 200:
        response_200 = AuditRecordArray.from_dict(response.json())



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, AuditRecordArray]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    number: Union[Unset, int] = 3,
    units: Union[Unset, GetAuditRecordsForTimePeriodUnits] = GetAuditRecordsForTimePeriodUnits.MONTHS,
    search_string: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 1000,

) -> Response[Union[Any, AuditRecordArray]]:
    """ Get audit records for time period

     Returns records from the audit log, for a time period back from the current
    date. For example, you can use this method to get the last 3 months of records.

    This contains information about events like space exports, group membership
    changes, app installations, etc. For more information, see
    [Audit log](https://confluence.atlassian.com/confcloud/audit-log-802164269.html)
    in the Confluence administrator's guide.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        number (Union[Unset, int]):  Default: 3.
        units (Union[Unset, GetAuditRecordsForTimePeriodUnits]):  Default:
            GetAuditRecordsForTimePeriodUnits.MONTHS.
        search_string (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AuditRecordArray]]
     """


    kwargs = _get_kwargs(
        number=number,
units=units,
search_string=search_string,
start=start,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    number: Union[Unset, int] = 3,
    units: Union[Unset, GetAuditRecordsForTimePeriodUnits] = GetAuditRecordsForTimePeriodUnits.MONTHS,
    search_string: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 1000,

) -> Optional[Union[Any, AuditRecordArray]]:
    """ Get audit records for time period

     Returns records from the audit log, for a time period back from the current
    date. For example, you can use this method to get the last 3 months of records.

    This contains information about events like space exports, group membership
    changes, app installations, etc. For more information, see
    [Audit log](https://confluence.atlassian.com/confcloud/audit-log-802164269.html)
    in the Confluence administrator's guide.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        number (Union[Unset, int]):  Default: 3.
        units (Union[Unset, GetAuditRecordsForTimePeriodUnits]):  Default:
            GetAuditRecordsForTimePeriodUnits.MONTHS.
        search_string (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AuditRecordArray]
     """


    return sync_detailed(
        client=client,
number=number,
units=units,
search_string=search_string,
start=start,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    number: Union[Unset, int] = 3,
    units: Union[Unset, GetAuditRecordsForTimePeriodUnits] = GetAuditRecordsForTimePeriodUnits.MONTHS,
    search_string: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 1000,

) -> Response[Union[Any, AuditRecordArray]]:
    """ Get audit records for time period

     Returns records from the audit log, for a time period back from the current
    date. For example, you can use this method to get the last 3 months of records.

    This contains information about events like space exports, group membership
    changes, app installations, etc. For more information, see
    [Audit log](https://confluence.atlassian.com/confcloud/audit-log-802164269.html)
    in the Confluence administrator's guide.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        number (Union[Unset, int]):  Default: 3.
        units (Union[Unset, GetAuditRecordsForTimePeriodUnits]):  Default:
            GetAuditRecordsForTimePeriodUnits.MONTHS.
        search_string (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, AuditRecordArray]]
     """


    kwargs = _get_kwargs(
        number=number,
units=units,
search_string=search_string,
start=start,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    number: Union[Unset, int] = 3,
    units: Union[Unset, GetAuditRecordsForTimePeriodUnits] = GetAuditRecordsForTimePeriodUnits.MONTHS,
    search_string: Union[Unset, str] = UNSET,
    start: Union[Unset, int] = 0,
    limit: Union[Unset, int] = 1000,

) -> Optional[Union[Any, AuditRecordArray]]:
    """ Get audit records for time period

     Returns records from the audit log, for a time period back from the current
    date. For example, you can use this method to get the last 3 months of records.

    This contains information about events like space exports, group membership
    changes, app installations, etc. For more information, see
    [Audit log](https://confluence.atlassian.com/confcloud/audit-log-802164269.html)
    in the Confluence administrator's guide.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        number (Union[Unset, int]):  Default: 3.
        units (Union[Unset, GetAuditRecordsForTimePeriodUnits]):  Default:
            GetAuditRecordsForTimePeriodUnits.MONTHS.
        search_string (Union[Unset, str]):
        start (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 1000.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, AuditRecordArray]
     """


    return (await asyncio_detailed(
        client=client,
number=number,
units=units,
search_string=search_string,
start=start,
limit=limit,

    )).parsed
