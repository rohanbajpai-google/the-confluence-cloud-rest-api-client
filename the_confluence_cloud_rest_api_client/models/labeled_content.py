from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.labeled_content_type import LabeledContentType






T = TypeVar("T", bound="LabeledContent")



@_attrs_define
class LabeledContent:
    """ 
        Attributes:
            content_type (LabeledContentType):
            content_id (int):
            title (str): Title of the content.
     """

    content_type: LabeledContentType
    content_id: int
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        content_type = self.content_type.value

        content_id = self.content_id

        title = self.title


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "contentType": content_type,
            "contentId": content_id,
            "title": title,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_type = LabeledContentType(d.pop("contentType"))




        content_id = d.pop("contentId")

        title = d.pop("title")

        labeled_content = cls(
            content_type=content_type,
            content_id=content_id,
            title=title,
        )


        labeled_content.additional_properties = d
        return labeled_content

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
