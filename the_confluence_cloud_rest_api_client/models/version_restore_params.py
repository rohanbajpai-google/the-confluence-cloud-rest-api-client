from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="VersionRestoreParams")



@_attrs_define
class VersionRestoreParams:
    """ 
        Attributes:
            version_number (int): The version number to be restored.
            message (str): Description for the version.
            restore_title (Union[Unset, bool]): If true, the content title will be the same as the title from the version
                restored. Defaults to `false`. Default: False.
     """

    version_number: int
    message: str
    restore_title: Union[Unset, bool] = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version_number = self.version_number

        message = self.message

        restore_title = self.restore_title


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "versionNumber": version_number,
            "message": message,
        })
        if restore_title is not UNSET:
            field_dict["restoreTitle"] = restore_title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version_number = d.pop("versionNumber")

        message = d.pop("message")

        restore_title = d.pop("restoreTitle", UNSET)

        version_restore_params = cls(
            version_number=version_number,
            message=message,
            restore_title=restore_title,
        )


        version_restore_params.additional_properties = d
        return version_restore_params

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
