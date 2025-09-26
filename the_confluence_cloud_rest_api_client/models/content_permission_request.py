from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_permission_request_operation import ContentPermissionRequestOperation
from typing import cast

if TYPE_CHECKING:
  from ..models.permission_subject_with_group_id import PermissionSubjectWithGroupId





T = TypeVar("T", bound="ContentPermissionRequest")



@_attrs_define
class ContentPermissionRequest:
    """ This object represents the request for the content permission check API.

        Attributes:
            subject (PermissionSubjectWithGroupId): The user or group that the permission applies to.
            operation (ContentPermissionRequestOperation): The content permission operation to check.
     """

    subject: 'PermissionSubjectWithGroupId'
    operation: ContentPermissionRequestOperation
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.permission_subject_with_group_id import PermissionSubjectWithGroupId
        subject = self.subject.to_dict()

        operation = self.operation.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "subject": subject,
            "operation": operation,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission_subject_with_group_id import PermissionSubjectWithGroupId
        d = dict(src_dict)
        subject = PermissionSubjectWithGroupId.from_dict(d.pop("subject"))




        operation = ContentPermissionRequestOperation(d.pop("operation"))




        content_permission_request = cls(
            subject=subject,
            operation=operation,
        )


        content_permission_request.additional_properties = d
        return content_permission_request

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
