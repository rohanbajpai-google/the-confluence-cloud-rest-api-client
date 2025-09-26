from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.version_restore_operation_key import VersionRestoreOperationKey
from typing import cast

if TYPE_CHECKING:
  from ..models.version_restore_params import VersionRestoreParams





T = TypeVar("T", bound="VersionRestore")



@_attrs_define
class VersionRestore:
    """ 
        Attributes:
            operation_key (VersionRestoreOperationKey): Set to 'restore'.
            params (VersionRestoreParams):
     """

    operation_key: VersionRestoreOperationKey
    params: 'VersionRestoreParams'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.version_restore_params import VersionRestoreParams
        operation_key = self.operation_key.value

        params = self.params.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "operationKey": operation_key,
            "params": params,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.version_restore_params import VersionRestoreParams
        d = dict(src_dict)
        operation_key = VersionRestoreOperationKey(d.pop("operationKey"))




        params = VersionRestoreParams.from_dict(d.pop("params"))




        version_restore = cls(
            operation_key=operation_key,
            params=params,
        )


        version_restore.additional_properties = d
        return version_restore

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
