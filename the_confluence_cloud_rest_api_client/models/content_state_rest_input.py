from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="ContentStateRestInput")



@_attrs_define
class ContentStateRestInput:
    """ 
        Attributes:
            name (Union[Unset, str]): Name of content state. Maximum 20 characters.
            color (Union[Unset, str]): Color of state. Must be in 6 digit hex form (#FFFFFF). The default colors offered in
                the UI are:
                 #ff7452 (red),
                 #2684ff (blue),
                 #ffc400 (yellow),
                 #57d9a3 (green), and
                 #8777d9 (purple)
            id (Union[Unset, int]): id of state. This can be 0,1, or 2 if you wish to specify a default space state.
     """

    name: Union[Unset, str] = UNSET
    color: Union[Unset, str] = UNSET
    id: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        color = self.color

        id = self.id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if color is not UNSET:
            field_dict["color"] = color
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        color = d.pop("color", UNSET)

        id = d.pop("id", UNSET)

        content_state_rest_input = cls(
            name=name,
            color=color,
            id=id,
        )


        content_state_rest_input.additional_properties = d
        return content_state_rest_input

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
