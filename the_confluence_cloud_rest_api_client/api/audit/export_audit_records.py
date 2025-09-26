from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.export_audit_records_format import ExportAuditRecordsFormat
from ...types import File, FileTypes
from ...types import UNSET, Unset
from io import BytesIO
from typing import Union



def _get_kwargs(
    *,
    start_date: Union[Unset, str] = UNSET,
    end_date: Union[Unset, str] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    format_: Union[Unset, ExportAuditRecordsFormat] = ExportAuditRecordsFormat.CSV,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["startDate"] = start_date

    params["endDate"] = end_date

    params["searchString"] = search_string

    json_format_: Union[Unset, str] = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/audit/export",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, File]]:
    if response.status_code == 200:
        response_200 = File(
             payload = BytesIO(response.text)
        )



        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, File]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    start_date: Union[Unset, str] = UNSET,
    end_date: Union[Unset, str] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    format_: Union[Unset, ExportAuditRecordsFormat] = ExportAuditRecordsFormat.CSV,

) -> Response[Union[Any, File]]:
    """ Export audit records

     Exports audit records as a CSV file or ZIP file.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        search_string (Union[Unset, str]):
        format_ (Union[Unset, ExportAuditRecordsFormat]):  Default: ExportAuditRecordsFormat.CSV.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, File]]
     """


    kwargs = _get_kwargs(
        start_date=start_date,
end_date=end_date,
search_string=search_string,
format_=format_,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    start_date: Union[Unset, str] = UNSET,
    end_date: Union[Unset, str] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    format_: Union[Unset, ExportAuditRecordsFormat] = ExportAuditRecordsFormat.CSV,

) -> Optional[Union[Any, File]]:
    """ Export audit records

     Exports audit records as a CSV file or ZIP file.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        search_string (Union[Unset, str]):
        format_ (Union[Unset, ExportAuditRecordsFormat]):  Default: ExportAuditRecordsFormat.CSV.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, File]
     """


    return sync_detailed(
        client=client,
start_date=start_date,
end_date=end_date,
search_string=search_string,
format_=format_,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    start_date: Union[Unset, str] = UNSET,
    end_date: Union[Unset, str] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    format_: Union[Unset, ExportAuditRecordsFormat] = ExportAuditRecordsFormat.CSV,

) -> Response[Union[Any, File]]:
    """ Export audit records

     Exports audit records as a CSV file or ZIP file.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        search_string (Union[Unset, str]):
        format_ (Union[Unset, ExportAuditRecordsFormat]):  Default: ExportAuditRecordsFormat.CSV.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, File]]
     """


    kwargs = _get_kwargs(
        start_date=start_date,
end_date=end_date,
search_string=search_string,
format_=format_,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    start_date: Union[Unset, str] = UNSET,
    end_date: Union[Unset, str] = UNSET,
    search_string: Union[Unset, str] = UNSET,
    format_: Union[Unset, ExportAuditRecordsFormat] = ExportAuditRecordsFormat.CSV,

) -> Optional[Union[Any, File]]:
    """ Export audit records

     Exports audit records as a CSV file or ZIP file.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    'Confluence Administrator' global permission.

    Args:
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        search_string (Union[Unset, str]):
        format_ (Union[Unset, ExportAuditRecordsFormat]):  Default: ExportAuditRecordsFormat.CSV.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, File]
     """


    return (await asyncio_detailed(
        client=client,
start_date=start_date,
end_date=end_date,
search_string=search_string,
format_=format_,

    )).parsed
