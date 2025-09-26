from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="AttachmentUpdateMetadata")



@_attrs_define
class AttachmentUpdateMetadata:
    """ 
        Attributes:
            media_type (Union[Unset, str]): The media type of the attachment, e.g. 'img/jpg'.
            comment (Union[Unset, str]): The comment for this update.
     """

    media_type: Union[Unset, str] = UNSET
    comment: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        media_type = self.media_type

        comment = self.comment


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if media_type is not UNSET:
            field_dict["mediaType"] = media_type
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        media_type = d.pop("mediaType", UNSET)

        comment = d.pop("comment", UNSET)

        attachment_update_metadata = cls(
            media_type=media_type,
            comment=comment,
        )


        attachment_update_metadata.additional_properties = d
        return attachment_update_metadata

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
