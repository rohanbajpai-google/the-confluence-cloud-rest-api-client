from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.space_permission_request_operation_key import SpacePermissionRequestOperationKey
from ..models.space_permission_request_operation_target import SpacePermissionRequestOperationTarget






T = TypeVar("T", bound="SpacePermissionRequestOperation")



@_attrs_define
class SpacePermissionRequestOperation:
    """ 
        Attributes:
            key (SpacePermissionRequestOperationKey):
            target (SpacePermissionRequestOperationTarget): The space or content type that the operation applies to.
     """

    key: SpacePermissionRequestOperationKey
    target: SpacePermissionRequestOperationTarget
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key = self.key.value

        target = self.target.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "target": target,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = SpacePermissionRequestOperationKey(d.pop("key"))




        target = SpacePermissionRequestOperationTarget(d.pop("target"))




        space_permission_request_operation = cls(
            key=key,
            target=target,
        )


        space_permission_request_operation.additional_properties = d
        return space_permission_request_operation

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
