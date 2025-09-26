from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="NavigationLookAndFeelType0HoverOrFocus")



@_attrs_define
class NavigationLookAndFeelType0HoverOrFocus:
    """ 
        Attributes:
            background_color (str):
            color (str):
     """

    background_color: str
    color: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        background_color = self.background_color

        color = self.color


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "backgroundColor": background_color,
            "color": color,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        background_color = d.pop("backgroundColor")

        color = d.pop("color")

        navigation_look_and_feel_type_0_hover_or_focus = cls(
            background_color=background_color,
            color=color,
        )


        navigation_look_and_feel_type_0_hover_or_focus.additional_properties = d
        return navigation_look_and_feel_type_0_hover_or_focus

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
