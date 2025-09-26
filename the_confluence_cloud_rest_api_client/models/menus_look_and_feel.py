from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.menus_look_and_feel_hover_or_focus import MenusLookAndFeelHoverOrFocus





T = TypeVar("T", bound="MenusLookAndFeel")



@_attrs_define
class MenusLookAndFeel:
    """ 
        Attributes:
            hover_or_focus (MenusLookAndFeelHoverOrFocus):
            color (str):
     """

    hover_or_focus: 'MenusLookAndFeelHoverOrFocus'
    color: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.menus_look_and_feel_hover_or_focus import MenusLookAndFeelHoverOrFocus
        hover_or_focus = self.hover_or_focus.to_dict()

        color = self.color


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hoverOrFocus": hover_or_focus,
            "color": color,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.menus_look_and_feel_hover_or_focus import MenusLookAndFeelHoverOrFocus
        d = dict(src_dict)
        hover_or_focus = MenusLookAndFeelHoverOrFocus.from_dict(d.pop("hoverOrFocus"))




        color = d.pop("color")

        menus_look_and_feel = cls(
            hover_or_focus=hover_or_focus,
            color=color,
        )


        menus_look_and_feel.additional_properties = d
        return menus_look_and_feel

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
