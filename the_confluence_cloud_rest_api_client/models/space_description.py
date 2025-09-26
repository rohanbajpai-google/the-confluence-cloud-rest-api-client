from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.space_description_representation import SpaceDescriptionRepresentation
from typing import cast

if TYPE_CHECKING:
  from ..models.space_description_embedded_content_item import SpaceDescriptionEmbeddedContentItem





T = TypeVar("T", bound="SpaceDescription")



@_attrs_define
class SpaceDescription:
    """ 
        Attributes:
            value (str):
            representation (SpaceDescriptionRepresentation):
            embedded_content (list['SpaceDescriptionEmbeddedContentItem']):
     """

    value: str
    representation: SpaceDescriptionRepresentation
    embedded_content: list['SpaceDescriptionEmbeddedContentItem']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.space_description_embedded_content_item import SpaceDescriptionEmbeddedContentItem
        value = self.value

        representation = self.representation.value

        embedded_content = []
        for embedded_content_item_data in self.embedded_content:
            embedded_content_item = embedded_content_item_data.to_dict()
            embedded_content.append(embedded_content_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "representation": representation,
            "embeddedContent": embedded_content,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_description_embedded_content_item import SpaceDescriptionEmbeddedContentItem
        d = dict(src_dict)
        value = d.pop("value")

        representation = SpaceDescriptionRepresentation(d.pop("representation"))




        embedded_content = []
        _embedded_content = d.pop("embeddedContent")
        for embedded_content_item_data in (_embedded_content):
            embedded_content_item = SpaceDescriptionEmbeddedContentItem.from_dict(embedded_content_item_data)



            embedded_content.append(embedded_content_item)


        space_description = cls(
            value=value,
            representation=representation,
            embedded_content=embedded_content,
        )


        space_description.additional_properties = d
        return space_description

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
