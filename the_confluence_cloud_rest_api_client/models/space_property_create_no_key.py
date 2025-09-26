from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import cast, Union

if TYPE_CHECKING:
  from ..models.property_value_type_2 import PropertyValueType2





T = TypeVar("T", bound="SpacePropertyCreateNoKey")



@_attrs_define
class SpacePropertyCreateNoKey:
    """ 
        Attributes:
            value (Union['PropertyValueType2', bool, list[str], str]): The value of the property. This can be empty or a
                complex object. 64KB Size Limit
                For example,
                ```
                "value": {
                  "example1": "value",
                  "example2": true,
                  "example3": 123,
                  "example4": ["value1", "value2"],
                }
                ```
     """

    value: Union['PropertyValueType2', bool, list[str], str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.property_value_type_2 import PropertyValueType2
        value: Union[bool, dict[str, Any], list[str], str]
        if isinstance(self.value, list):
            value = self.value


        elif isinstance(self.value, PropertyValueType2):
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
        from ..models.property_value_type_2 import PropertyValueType2
        d = dict(src_dict)
        def _parse_value(data: object) -> Union['PropertyValueType2', bool, list[str], str]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_property_value_type_0 = cast(list[str], data)

                return componentsschemas_property_value_type_0
            except: # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_property_value_type_2 = PropertyValueType2.from_dict(data)



                return componentsschemas_property_value_type_2
            except: # noqa: E722
                pass
            return cast(Union['PropertyValueType2', bool, list[str], str], data)

        value = _parse_value(d.pop("value"))


        space_property_create_no_key = cls(
            value=value,
        )


        space_property_create_no_key.additional_properties = d
        return space_property_create_no_key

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
