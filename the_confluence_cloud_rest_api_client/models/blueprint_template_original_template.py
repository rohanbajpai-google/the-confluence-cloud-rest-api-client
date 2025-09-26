from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="BlueprintTemplateOriginalTemplate")



@_attrs_define
class BlueprintTemplateOriginalTemplate:
    """ 
        Attributes:
            plugin_key (str):
            module_key (str):
     """

    plugin_key: str
    module_key: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        plugin_key = self.plugin_key

        module_key = self.module_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "pluginKey": plugin_key,
            "moduleKey": module_key,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plugin_key = d.pop("pluginKey")

        module_key = d.pop("moduleKey")

        blueprint_template_original_template = cls(
            plugin_key=plugin_key,
            module_key=module_key,
        )


        blueprint_template_original_template.additional_properties = d
        return blueprint_template_original_template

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
