from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="ContentChildTypeAttachment")



@_attrs_define
class ContentChildTypeAttachment:
    """ 
        Attributes:
            value (bool):
            field_links (GenericLinks):
     """

    value: bool
    field_links: 'GenericLinks'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        value = self.value

        field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "_links": field_links,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        value = d.pop("value")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        content_child_type_attachment = cls(
            value=value,
            field_links=field_links,
        )


        content_child_type_attachment.additional_properties = d
        return content_child_type_attachment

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
