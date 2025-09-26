from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.space_permission_custom_content_operations_item import SpacePermissionCustomContentOperationsItem
  from ..models.permission_subject import PermissionSubject





T = TypeVar("T", bound="SpacePermissionCustomContent")



@_attrs_define
class SpacePermissionCustomContent:
    """ This object represents a list of space permissions for custom content type for an individual user. Permissions
    consist of
    a subjects object and a list with at least one operation object.

        Attributes:
            subject (PermissionSubject): The user or group that the permission applies to.
            operations (list['SpacePermissionCustomContentOperationsItem']):
     """

    subject: 'PermissionSubject'
    operations: list['SpacePermissionCustomContentOperationsItem']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.space_permission_custom_content_operations_item import SpacePermissionCustomContentOperationsItem
        from ..models.permission_subject import PermissionSubject
        subject = self.subject.to_dict()

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "subject": subject,
            "operations": operations,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_permission_custom_content_operations_item import SpacePermissionCustomContentOperationsItem
        from ..models.permission_subject import PermissionSubject
        d = dict(src_dict)
        subject = PermissionSubject.from_dict(d.pop("subject"))




        operations = []
        _operations = d.pop("operations")
        for operations_item_data in (_operations):
            operations_item = SpacePermissionCustomContentOperationsItem.from_dict(operations_item_data)



            operations.append(operations_item)


        space_permission_custom_content = cls(
            subject=subject,
            operations=operations,
        )


        space_permission_custom_content.additional_properties = d
        return space_permission_custom_content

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
