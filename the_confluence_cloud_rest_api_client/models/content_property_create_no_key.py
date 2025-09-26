from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import cast, Union

if TYPE_CHECKING:
  from ..models.content_property_create_no_key_value_type_2 import ContentPropertyCreateNoKeyValueType2





T = TypeVar("T", bound="ContentPropertyCreateNoKey")



@_attrs_define
class ContentPropertyCreateNoKey:
    """ 
        Attributes:
            value (Union['ContentPropertyCreateNoKeyValueType2', bool, list[str], str]): The value of the content property.
                This can be empty or a complex object.
     """

    value: Union['ContentPropertyCreateNoKeyValueType2', bool, list[str], str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_property_create_no_key_value_type_2 import ContentPropertyCreateNoKeyValueType2
        value: Union[bool, dict[str, Any], list[str], str]
        if isinstance(self.value, list):
            value = self.value


        elif isinstance(self.value, ContentPropertyCreateNoKeyValueType2):
            value = self.value.to_dict()
        else:
            value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_property_create_no_key_value_type_2 import ContentPropertyCreateNoKeyValueType2
        d = dict(src_dict)
        def _parse_value(data: object) -> Union['ContentPropertyCreateNoKeyValueType2', bool, list[str], str]:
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
                value_type_2 = ContentPropertyCreateNoKeyValueType2.from_dict(data)



                return value_type_2
            except: # noqa: E722
                pass
            return cast(Union['ContentPropertyCreateNoKeyValueType2', bool, list[str], str], data)

        value = _parse_value(d.pop("value"))


        content_property_create_no_key = cls(
            value=value,
        )


        content_property_create_no_key.additional_properties = d
        return content_property_create_no_key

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
