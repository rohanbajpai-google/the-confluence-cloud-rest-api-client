from http import HTTPStatus
from typing import Any, Optional, Union, cast

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.account_id_email_record import AccountIdEmailRecord
from typing import cast



def _get_kwargs(
    *,
    account_id: list[str],

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_account_id = account_id


    params["accountId"] = json_account_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wiki/rest/api/user/email/bulk",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Optional[Union[Any, list['AccountIdEmailRecord']]]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_account_id_email_record_array_item_data in (_response_200):
            componentsschemas_account_id_email_record_array_item = AccountIdEmailRecord.from_dict(componentsschemas_account_id_email_record_array_item_data)



            response_200.append(componentsschemas_account_id_email_record_array_item)

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 501:
        response_501 = cast(Any, None)
        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[Union[Any, list['AccountIdEmailRecord']]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    account_id: list[str],

) -> Response[Union[Any, list['AccountIdEmailRecord']]]:
    """ Get user email addresses in batch

     Returns a user's email address regardless of the user’s profile visibility settings. For Connect
    apps, this API is only available to apps approved by
    Atlassian, according to these [guidelines](https://community.developer.atlassian.com/t/guidelines-
    for-requesting-access-to-email-address/27603).
    For Forge apps, this API only supports access via asApp() requests.

    Any accounts which are not available will not be included in the result.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AccountIdEmailRecord']]]
     """


    kwargs = _get_kwargs(
        account_id=account_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    account_id: list[str],

) -> Optional[Union[Any, list['AccountIdEmailRecord']]]:
    """ Get user email addresses in batch

     Returns a user's email address regardless of the user’s profile visibility settings. For Connect
    apps, this API is only available to apps approved by
    Atlassian, according to these [guidelines](https://community.developer.atlassian.com/t/guidelines-
    for-requesting-access-to-email-address/27603).
    For Forge apps, this API only supports access via asApp() requests.

    Any accounts which are not available will not be included in the result.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AccountIdEmailRecord']]
     """


    return sync_detailed(
        client=client,
account_id=account_id,

    ).parsed

async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    account_id: list[str],

) -> Response[Union[Any, list['AccountIdEmailRecord']]]:
    """ Get user email addresses in batch

     Returns a user's email address regardless of the user’s profile visibility settings. For Connect
    apps, this API is only available to apps approved by
    Atlassian, according to these [guidelines](https://community.developer.atlassian.com/t/guidelines-
    for-requesting-access-to-email-address/27603).
    For Forge apps, this API only supports access via asApp() requests.

    Any accounts which are not available will not be included in the result.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, list['AccountIdEmailRecord']]]
     """


    kwargs = _get_kwargs(
        account_id=account_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    account_id: list[str],

) -> Optional[Union[Any, list['AccountIdEmailRecord']]]:
    """ Get user email addresses in batch

     Returns a user's email address regardless of the user’s profile visibility settings. For Connect
    apps, this API is only available to apps approved by
    Atlassian, according to these [guidelines](https://community.developer.atlassian.com/t/guidelines-
    for-requesting-access-to-email-address/27603).
    For Forge apps, this API only supports access via asApp() requests.

    Any accounts which are not available will not be included in the result.

    **[Permissions](https://confluence.atlassian.com/x/_AozKw) required**:
    Permission to access the Confluence site ('Can use' global permission).

    Args:
        account_id (list[str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, list['AccountIdEmailRecord']]
     """


    return (await asyncio_detailed(
        client=client,
account_id=account_id,

    )).parsed
