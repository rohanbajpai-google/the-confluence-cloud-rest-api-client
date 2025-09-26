from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.space_permission_custom_content_operations_item_key import SpacePermissionCustomContentOperationsItemKey






T = TypeVar("T", bound="SpacePermissionCustomContentOperationsItem")



@_attrs_define
class SpacePermissionCustomContentOperationsItem:
    """ 
        Attributes:
            key (SpacePermissionCustomContentOperationsItemKey): The operation type
            target (str): The custom content type
            access (bool): Grant or restrict access
     """

    key: SpacePermissionCustomContentOperationsItemKey
    target: str
    access: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key = self.key.value

        target = self.target

        access = self.access


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "target": target,
            "access": access,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = SpacePermissionCustomContentOperationsItemKey(d.pop("key"))




        target = d.pop("target")

        access = d.pop("access")

        space_permission_custom_content_operations_item = cls(
            key=key,
            target=target,
            access=access,
        )


        space_permission_custom_content_operations_item.additional_properties = d
        return space_permission_custom_content_operations_item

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
