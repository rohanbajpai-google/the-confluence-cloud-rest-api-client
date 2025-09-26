from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_body_create_representation import ContentBodyCreateRepresentation






T = TypeVar("T", bound="ContentBodyCreate")



@_attrs_define
class ContentBodyCreate:
    """ This object is used when creating or updating content.

        Attributes:
            value (str): The body of the content in the relevant format.
            representation (ContentBodyCreateRepresentation): The content format type. Set the value of this property to
                the name of the format being used, e.g. 'storage'.
     """

    value: str
    representation: ContentBodyCreateRepresentation
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        representation = self.representation.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "representation": representation,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        representation = ContentBodyCreateRepresentation(d.pop("representation"))




        content_body_create = cls(
            value=value,
            representation=representation,
        )


        content_body_create.additional_properties = d
        return content_body_create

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
