from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime






T = TypeVar("T", bound="ContentPropertyVersion")



@_attrs_define
class ContentPropertyVersion:
    """ 
        Attributes:
            when (datetime.datetime):
            message (str):
            number (int):
            minor_edit (bool):
            content_type_modified (Union[Unset, bool]): True if content type is modifed in this version (e.g. page to blog)
     """

    when: datetime.datetime
    message: str
    number: int
    minor_edit: bool
    content_type_modified: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        when = self.when.isoformat()

        message = self.message

        number = self.number

        minor_edit = self.minor_edit

        content_type_modified = self.content_type_modified


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "when": when,
            "message": message,
            "number": number,
            "minorEdit": minor_edit,
        })
        if content_type_modified is not UNSET:
            field_dict["contentTypeModified"] = content_type_modified

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        when = isoparse(d.pop("when"))




        message = d.pop("message")

        number = d.pop("number")

        minor_edit = d.pop("minorEdit")

        content_type_modified = d.pop("contentTypeModified", UNSET)

        content_property_version = cls(
            when=when,
            message=message,
            number=number,
            minor_edit=minor_edit,
            content_type_modified=content_type_modified,
        )


        content_property_version.additional_properties = d
        return content_property_version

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
