from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from typing import cast, Union

if TYPE_CHECKING:
  from ..models.generic_links_additional_property_type_0 import GenericLinksAdditionalPropertyType0





T = TypeVar("T", bound="GenericLinks")



@_attrs_define
class GenericLinks:
    """ 
     """

    additional_properties: dict[str, Union['GenericLinksAdditionalPropertyType0', str]] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links_additional_property_type_0 import GenericLinksAdditionalPropertyType0
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            
            if isinstance(prop, GenericLinksAdditionalPropertyType0):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links_additional_property_type_0 import GenericLinksAdditionalPropertyType0
        d = dict(src_dict)
        generic_links = cls(
        )


        additional_properties = {}
        for prop_name, prop_dict in d.items():
            def _parse_additional_property(data: object) -> Union['GenericLinksAdditionalPropertyType0', str]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    additional_property_type_0 = GenericLinksAdditionalPropertyType0.from_dict(data)



                    return additional_property_type_0
                except: # noqa: E722
                    pass
                return cast(Union['GenericLinksAdditionalPropertyType0', str], data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        generic_links.additional_properties = additional_properties
        return generic_links

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Union['GenericLinksAdditionalPropertyType0', str]:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Union['GenericLinksAdditionalPropertyType0', str]) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
