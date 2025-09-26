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
  from ..models.top_navigation_look_and_feel_hover_or_focus import TopNavigationLookAndFeelHoverOrFocus





T = TypeVar("T", bound="TopNavigationLookAndFeel")



@_attrs_define
class TopNavigationLookAndFeel:
    """ 
        Attributes:
            highlight_color (str):
            color (Union[None, Unset, str]):
            hover_or_focus (Union[Unset, TopNavigationLookAndFeelHoverOrFocus]):
     """

    highlight_color: str
    color: Union[None, Unset, str] = UNSET
    hover_or_focus: Union[Unset, 'TopNavigationLookAndFeelHoverOrFocus'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.top_navigation_look_and_feel_hover_or_focus import TopNavigationLookAndFeelHoverOrFocus
        highlight_color = self.highlight_color

        color: Union[None, Unset, str]
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        hover_or_focus: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.hover_or_focus, Unset):
            hover_or_focus = self.hover_or_focus.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "highlightColor": highlight_color,
        })
        if color is not UNSET:
            field_dict["color"] = color
        if hover_or_focus is not UNSET:
            field_dict["hoverOrFocus"] = hover_or_focus

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.top_navigation_look_and_feel_hover_or_focus import TopNavigationLookAndFeelHoverOrFocus
        d = dict(src_dict)
        highlight_color = d.pop("highlightColor")

        def _parse_color(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        color = _parse_color(d.pop("color", UNSET))


        _hover_or_focus = d.pop("hoverOrFocus", UNSET)
        hover_or_focus: Union[Unset, TopNavigationLookAndFeelHoverOrFocus]
        if isinstance(_hover_or_focus,  Unset):
            hover_or_focus = UNSET
        else:
            hover_or_focus = TopNavigationLookAndFeelHoverOrFocus.from_dict(_hover_or_focus)




        top_navigation_look_and_feel = cls(
            highlight_color=highlight_color,
            color=color,
            hover_or_focus=hover_or_focus,
        )


        top_navigation_look_and_feel.additional_properties = d
        return top_navigation_look_and_feel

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
