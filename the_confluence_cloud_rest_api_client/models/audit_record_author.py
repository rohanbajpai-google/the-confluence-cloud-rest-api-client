from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.audit_record_author_type import AuditRecordAuthorType
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.operation_check_result import OperationCheckResult





T = TypeVar("T", bound="AuditRecordAuthor")



@_attrs_define
class AuditRecordAuthor:
    """ 
        Attributes:
            type_ (AuditRecordAuthorType):  Default: AuditRecordAuthorType.USER.
            display_name (str):
            operations (Union[None, Unset, list['OperationCheckResult']]):
            username (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
            user_key (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
            account_id (Union[None, Unset, str]): The account ID of the user, which uniquely identifies the user across all
                Atlassian products.
                For example, `384093:32b4d9w0-f6a5-3535-11a3-9c8c88d10192`.
            account_type (Union[Unset, str]):
            external_collaborator (Union[Unset, bool]): This is deprecated. Use `isGuest` instead.
            is_external_collaborator (Union[Unset, bool]): This is deprecated. Use `isGuest` instead. Whether the user is an
                external collaborator user
            is_guest (Union[Unset, bool]): Whether the user is a guest user
            public_name (Union[Unset, str]): The public name or nickname of the user. Will always contain a value.
     """

    display_name: str
    type_: AuditRecordAuthorType = AuditRecordAuthorType.USER
    operations: Union[None, Unset, list['OperationCheckResult']] = UNSET
    username: Union[None, Unset, str] = UNSET
    user_key: Union[None, Unset, str] = UNSET
    account_id: Union[None, Unset, str] = UNSET
    account_type: Union[Unset, str] = UNSET
    external_collaborator: Union[Unset, bool] = UNSET
    is_external_collaborator: Union[Unset, bool] = UNSET
    is_guest: Union[Unset, bool] = UNSET
    public_name: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.operation_check_result import OperationCheckResult
        type_ = self.type_.value

        display_name = self.display_name

        operations: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.operations, Unset):
            operations = UNSET
        elif isinstance(self.operations, list):
            operations = []
            for operations_type_0_item_data in self.operations:
                operations_type_0_item = operations_type_0_item_data.to_dict()
                operations.append(operations_type_0_item)


        else:
            operations = self.operations

        username: Union[None, Unset, str]
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        user_key: Union[None, Unset, str]
        if isinstance(self.user_key, Unset):
            user_key = UNSET
        else:
            user_key = self.user_key

        account_id: Union[None, Unset, str]
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        account_type = self.account_type

        external_collaborator = self.external_collaborator

        is_external_collaborator = self.is_external_collaborator

        is_guest = self.is_guest

        public_name = self.public_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "displayName": display_name,
        })
        if operations is not UNSET:
            field_dict["operations"] = operations
        if username is not UNSET:
            field_dict["username"] = username
        if user_key is not UNSET:
            field_dict["userKey"] = user_key
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if external_collaborator is not UNSET:
            field_dict["externalCollaborator"] = external_collaborator
        if is_external_collaborator is not UNSET:
            field_dict["isExternalCollaborator"] = is_external_collaborator
        if is_guest is not UNSET:
            field_dict["isGuest"] = is_guest
        if public_name is not UNSET:
            field_dict["publicName"] = public_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.operation_check_result import OperationCheckResult
        d = dict(src_dict)
        type_ = AuditRecordAuthorType(d.pop("type"))




        display_name = d.pop("displayName")

        def _parse_operations(data: object) -> Union[None, Unset, list['OperationCheckResult']]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                operations_type_0 = []
                _operations_type_0 = data
                for operations_type_0_item_data in (_operations_type_0):
                    operations_type_0_item = OperationCheckResult.from_dict(operations_type_0_item_data)



                    operations_type_0.append(operations_type_0_item)

                return operations_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, list['OperationCheckResult']], data)

        operations = _parse_operations(d.pop("operations", UNSET))


        def _parse_username(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        username = _parse_username(d.pop("username", UNSET))


        def _parse_user_key(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        user_key = _parse_user_key(d.pop("userKey", UNSET))


        def _parse_account_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))


        account_type = d.pop("accountType", UNSET)

        external_collaborator = d.pop("externalCollaborator", UNSET)

        is_external_collaborator = d.pop("isExternalCollaborator", UNSET)

        is_guest = d.pop("isGuest", UNSET)

        public_name = d.pop("publicName", UNSET)

        audit_record_author = cls(
            type_=type_,
            display_name=display_name,
            operations=operations,
            username=username,
            user_key=user_key,
            account_id=account_id,
            account_type=account_type,
            external_collaborator=external_collaborator,
            is_external_collaborator=is_external_collaborator,
            is_guest=is_guest,
            public_name=public_name,
        )


        audit_record_author.additional_properties = d
        return audit_record_author

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
