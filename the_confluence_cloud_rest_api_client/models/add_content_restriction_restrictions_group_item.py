from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_content_restriction_restrictions_group_item_type import AddContentRestrictionRestrictionsGroupItemType






T = TypeVar("T", bound="AddContentRestrictionRestrictionsGroupItem")



@_attrs_define
class AddContentRestrictionRestrictionsGroupItem:
    """ A group that the restriction will be applied to.

        Attributes:
            type_ (AddContentRestrictionRestrictionsGroupItemType): Set to 'group'.
            name (str): The name of the group.
     """

    type_: AddContentRestrictionRestrictionsGroupItemType
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "name": name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = AddContentRestrictionRestrictionsGroupItemType(d.pop("type"))




        name = d.pop("name")

        add_content_restriction_restrictions_group_item = cls(
            type_=type_,
            name=name,
        )


        add_content_restriction_restrictions_group_item.additional_properties = d
        return add_content_restriction_restrictions_group_item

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
