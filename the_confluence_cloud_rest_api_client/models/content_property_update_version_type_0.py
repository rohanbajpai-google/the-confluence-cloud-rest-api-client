from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="ContentPropertyUpdateVersionType0")



@_attrs_define
class ContentPropertyUpdateVersionType0:
    """ The version number of the property.

        Attributes:
            number (Union[int, str]): The new version for the updated content property. Set this to the
                current version number incremented by one. To get the current
                version number, use 'Get content property' and retrieve
                `version.number`.
            minor_edit (Union[Unset, bool]): If `minorEdit` is set to 'true', no notification email or activity
                stream will be generated for the change. Default: True.
     """

    number: Union[int, str]
    minor_edit: Union[Unset, bool] = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number: Union[int, str]
        number = self.number

        minor_edit = self.minor_edit


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
        })
        if minor_edit is not UNSET:
            field_dict["minorEdit"] = minor_edit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_number(data: object) -> Union[int, str]:
            return cast(Union[int, str], data)

        number = _parse_number(d.pop("number"))


        minor_edit = d.pop("minorEdit", UNSET)

        content_property_update_version_type_0 = cls(
            number=number,
            minor_edit=minor_edit,
        )


        content_property_update_version_type_0.additional_properties = d
        return content_property_update_version_type_0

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
