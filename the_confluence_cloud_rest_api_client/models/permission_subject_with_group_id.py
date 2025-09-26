from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.permission_subject_with_group_id_type import PermissionSubjectWithGroupIdType






T = TypeVar("T", bound="PermissionSubjectWithGroupId")



@_attrs_define
class PermissionSubjectWithGroupId:
    """ The user or group that the permission applies to.

        Attributes:
            type_ (PermissionSubjectWithGroupIdType):
            identifier (str): for `type=user`, identifier should be user's accountId or `anonymous` for anonymous users

                for `type=group`, identifier should be ID of the group
     """

    type_: PermissionSubjectWithGroupIdType
    identifier: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        identifier = self.identifier


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "identifier": identifier,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = PermissionSubjectWithGroupIdType(d.pop("type"))




        identifier = d.pop("identifier")

        permission_subject_with_group_id = cls(
            type_=type_,
            identifier=identifier,
        )


        permission_subject_with_group_id.additional_properties = d
        return permission_subject_with_group_id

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
