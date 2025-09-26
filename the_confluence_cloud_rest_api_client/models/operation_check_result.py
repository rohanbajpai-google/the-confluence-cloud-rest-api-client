from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.operation_check_result_operation import OperationCheckResultOperation






T = TypeVar("T", bound="OperationCheckResult")



@_attrs_define
class OperationCheckResult:
    """ An operation and the target entity that it applies to, e.g. create page.

        Attributes:
            operation (OperationCheckResultOperation): The operation itself.
            target_type (str): The space or content type that the operation applies to. Could be one of- - application -
                page - blogpost - comment - attachment - space
     """

    operation: OperationCheckResultOperation
    target_type: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        operation = self.operation.value

        target_type = self.target_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "operation": operation,
            "targetType": target_type,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operation = OperationCheckResultOperation(d.pop("operation"))




        target_type = d.pop("targetType")

        operation_check_result = cls(
            operation=operation,
            target_type=target_type,
        )


        operation_check_result.additional_properties = d
        return operation_check_result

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
