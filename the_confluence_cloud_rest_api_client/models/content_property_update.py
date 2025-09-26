from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import cast, Union

if TYPE_CHECKING:
  from ..models.content_property_update_value_type_2 import ContentPropertyUpdateValueType2
  from ..models.content_property_update_version_type_0 import ContentPropertyUpdateVersionType0





T = TypeVar("T", bound="ContentPropertyUpdate")



@_attrs_define
class ContentPropertyUpdate:
    """ 
        Attributes:
            value (Union['ContentPropertyUpdateValueType2', bool, list[str], str]): The value of the content property. This
                can be empty or a complex object.
            version (Union['ContentPropertyUpdateVersionType0', None]): The version number of the property.
     """

    value: Union['ContentPropertyUpdateValueType2', bool, list[str], str]
    version: Union['ContentPropertyUpdateVersionType0', None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_property_update_value_type_2 import ContentPropertyUpdateValueType2
        from ..models.content_property_update_version_type_0 import ContentPropertyUpdateVersionType0
        value: Union[bool, dict[str, Any], list[str], str]
        if isinstance(self.value, list):
            value = self.value


        elif isinstance(self.value, ContentPropertyUpdateValueType2):
            value = self.value.to_dict()
        else:
            value = self.value

        version: Union[None, dict[str, Any]]
        if isinstance(self.version, ContentPropertyUpdateVersionType0):
            version = self.version.to_dict()
        else:
            version = self.version


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "version": version,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_property_update_value_type_2 import ContentPropertyUpdateValueType2
        from ..models.content_property_update_version_type_0 import ContentPropertyUpdateVersionType0
        d = dict(src_dict)
        def _parse_value(data: object) -> Union['ContentPropertyUpdateValueType2', bool, list[str], str]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                value_type_0 = cast(list[str], data)

                return value_type_0
            except: # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = ContentPropertyUpdateValueType2.from_dict(data)



                return value_type_2
            except: # noqa: E722
                pass
            return cast(Union['ContentPropertyUpdateValueType2', bool, list[str], str], data)

        value = _parse_value(d.pop("value"))


        def _parse_version(data: object) -> Union['ContentPropertyUpdateVersionType0', None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                version_type_0 = ContentPropertyUpdateVersionType0.from_dict(data)



                return version_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContentPropertyUpdateVersionType0', None], data)

        version = _parse_version(d.pop("version"))


        content_property_update = cls(
            value=value,
            version=version,
        )


        content_property_update.additional_properties = d
        return content_property_update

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
