from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.look_and_feel_settings_selected import LookAndFeelSettingsSelected
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.look_and_feel import LookAndFeel





T = TypeVar("T", bound="LookAndFeelSettings")



@_attrs_define
class LookAndFeelSettings:
    """ 
        Attributes:
            selected (LookAndFeelSettingsSelected):
            global_ (LookAndFeel):
            custom (LookAndFeel):
            theme (Union[Unset, LookAndFeel]):
     """

    selected: LookAndFeelSettingsSelected
    global_: 'LookAndFeel'
    custom: 'LookAndFeel'
    theme: Union[Unset, 'LookAndFeel'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.look_and_feel import LookAndFeel
        selected = self.selected.value

        global_ = self.global_.to_dict()

        custom = self.custom.to_dict()

        theme: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "selected": selected,
            "global": global_,
            "custom": custom,
        })
        if theme is not UNSET:
            field_dict["theme"] = theme

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.look_and_feel import LookAndFeel
        d = dict(src_dict)
        selected = LookAndFeelSettingsSelected(d.pop("selected"))




        global_ = LookAndFeel.from_dict(d.pop("global"))




        custom = LookAndFeel.from_dict(d.pop("custom"))




        _theme = d.pop("theme", UNSET)
        theme: Union[Unset, LookAndFeel]
        if isinstance(_theme,  Unset):
            theme = UNSET
        else:
            theme = LookAndFeel.from_dict(_theme)




        look_and_feel_settings = cls(
            selected=selected,
            global_=global_,
            custom=custom,
            theme=theme,
        )


        look_and_feel_settings.additional_properties = d
        return look_and_feel_settings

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
