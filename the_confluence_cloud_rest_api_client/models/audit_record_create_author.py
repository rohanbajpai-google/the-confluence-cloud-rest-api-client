from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.audit_record_create_author_type import AuditRecordCreateAuthorType
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.operation_check_result import OperationCheckResult





T = TypeVar("T", bound="AuditRecordCreateAuthor")



@_attrs_define
class AuditRecordCreateAuthor:
    """ The user that actioned the event. If `author` is not specified, then all
    `author` properties will be set to null/empty, except for `type` which
    will be set to 'user'.

        Attributes:
            type_ (AuditRecordCreateAuthorType): Set to 'user'. Default: AuditRecordCreateAuthorType.USER.
            display_name (Union[Unset, str]): The name that is displayed on the audit log in the Confluence UI.
            operations (Union[Unset, list['OperationCheckResult']]): Always defaults to null.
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
     """

    type_: AuditRecordCreateAuthorType = AuditRecordCreateAuthorType.USER
    display_name: Union[Unset, str] = UNSET
    operations: Union[Unset, list['OperationCheckResult']] = UNSET
    username: Union[None, Unset, str] = UNSET
    user_key: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.operation_check_result import OperationCheckResult
        type_ = self.type_.value

        display_name = self.display_name

        operations: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)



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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if operations is not UNSET:
            field_dict["operations"] = operations
        if username is not UNSET:
            field_dict["username"] = username
        if user_key is not UNSET:
            field_dict["userKey"] = user_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.operation_check_result import OperationCheckResult
        d = dict(src_dict)
        type_ = AuditRecordCreateAuthorType(d.pop("type"))




        display_name = d.pop("displayName", UNSET)

        operations = []
        _operations = d.pop("operations", UNSET)
        for operations_item_data in (_operations or []):
            operations_item = OperationCheckResult.from_dict(operations_item_data)



            operations.append(operations_item)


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


        audit_record_create_author = cls(
            type_=type_,
            display_name=display_name,
            operations=operations,
            username=username,
            user_key=user_key,
        )


        audit_record_create_author.additional_properties = d
        return audit_record_create_author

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
