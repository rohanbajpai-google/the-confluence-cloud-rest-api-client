from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.space_property_create_space import SpacePropertyCreateSpace
  from ..models.property_value_type_2 import PropertyValueType2





T = TypeVar("T", bound="SpacePropertyCreate")



@_attrs_define
class SpacePropertyCreate:
    """ 
        Attributes:
            key (str): The key of the new property.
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
            space (Union[Unset, SpacePropertyCreateSpace]):
     """

    key: str
    value: Union['PropertyValueType2', bool, list[str], str]
    space: Union[Unset, 'SpacePropertyCreateSpace'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.space_property_create_space import SpacePropertyCreateSpace
        from ..models.property_value_type_2 import PropertyValueType2
        key = self.key

        value: Union[bool, dict[str, Any], list[str], str]
        if isinstance(self.value, list):
            value = self.value


        elif isinstance(self.value, PropertyValueType2):
            value = self.value.to_dict()
        else:
            value = self.value

        space: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.space, Unset):
            space = self.space.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "value": value,
        })
        if space is not UNSET:
            field_dict["space"] = space

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_property_create_space import SpacePropertyCreateSpace
        from ..models.property_value_type_2 import PropertyValueType2
        d = dict(src_dict)
        key = d.pop("key")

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


        _space = d.pop("space", UNSET)
        space: Union[Unset, SpacePropertyCreateSpace]
        if isinstance(_space,  Unset):
            space = UNSET
        else:
            space = SpacePropertyCreateSpace.from_dict(_space)




        space_property_create = cls(
            key=key,
            value=value,
            space=space,
        )


        space_property_create.additional_properties = d
        return space_property_create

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
