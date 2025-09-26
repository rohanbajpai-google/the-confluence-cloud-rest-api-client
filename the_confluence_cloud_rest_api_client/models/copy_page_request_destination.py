from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.copy_page_request_destination_type import CopyPageRequestDestinationType






T = TypeVar("T", bound="CopyPageRequestDestination")



@_attrs_define
class CopyPageRequestDestination:
    """ Defines where the page will be copied to, and can be one of the following types.

      - `parent_page`: page will be copied as a child of the specified parent page
      - `parent_content`: page will be copied as a child of the specified parent content
      - `space`: page will be copied to the specified space as a root page on the space
      - `existing_page`: page will be copied and replace the specified page

        Attributes:
            type_ (CopyPageRequestDestinationType):
            value (str): The space key for `space` type, and content id for `parent_page`, `parent_content`, and
                `existing_page`
     """

    type_: CopyPageRequestDestinationType
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "value": value,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = CopyPageRequestDestinationType(d.pop("type"))




        value = d.pop("value")

        copy_page_request_destination = cls(
            type_=type_,
            value=value,
        )


        copy_page_request_destination.additional_properties = d
        return copy_page_request_destination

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
