from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="ChangedValue")



@_attrs_define
class ChangedValue:
    """ 
        Attributes:
            name (str):
            old_value (str):
            new_value (str):
            hidden_old_value (Union[Unset, str]):
            hidden_new_value (Union[Unset, str]):
     """

    name: str
    old_value: str
    new_value: str
    hidden_old_value: Union[Unset, str] = UNSET
    hidden_new_value: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        old_value = self.old_value

        new_value = self.new_value

        hidden_old_value = self.hidden_old_value

        hidden_new_value = self.hidden_new_value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "oldValue": old_value,
            "newValue": new_value,
        })
        if hidden_old_value is not UNSET:
            field_dict["hiddenOldValue"] = hidden_old_value
        if hidden_new_value is not UNSET:
            field_dict["hiddenNewValue"] = hidden_new_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        old_value = d.pop("oldValue")

        new_value = d.pop("newValue")

        hidden_old_value = d.pop("hiddenOldValue", UNSET)

        hidden_new_value = d.pop("hiddenNewValue", UNSET)

        changed_value = cls(
            name=name,
            old_value=old_value,
            new_value=new_value,
            hidden_old_value=hidden_old_value,
            hidden_new_value=hidden_new_value,
        )


        changed_value.additional_properties = d
        return changed_value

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
