from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.look_and_feel_selection_look_and_feel_type import LookAndFeelSelectionLookAndFeelType






T = TypeVar("T", bound="LookAndFeelSelection")



@_attrs_define
class LookAndFeelSelection:
    """ Look and feel selection

        Attributes:
            space_key (str): The key of the space for which the look and feel settings will be
                set.
            look_and_feel_type (LookAndFeelSelectionLookAndFeelType):
     """

    space_key: str
    look_and_feel_type: LookAndFeelSelectionLookAndFeelType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        space_key = self.space_key

        look_and_feel_type = self.look_and_feel_type.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "spaceKey": space_key,
            "lookAndFeelType": look_and_feel_type,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        space_key = d.pop("spaceKey")

        look_and_feel_type = LookAndFeelSelectionLookAndFeelType(d.pop("lookAndFeelType"))




        look_and_feel_selection = cls(
            space_key=space_key,
            look_and_feel_type=look_and_feel_type,
        )


        look_and_feel_selection.additional_properties = d
        return look_and_feel_selection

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
