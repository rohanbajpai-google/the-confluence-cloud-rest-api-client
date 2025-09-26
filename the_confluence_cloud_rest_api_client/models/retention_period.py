from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retention_period_units import RetentionPeriodUnits






T = TypeVar("T", bound="RetentionPeriod")



@_attrs_define
class RetentionPeriod:
    """ 
        Attributes:
            number (int): The number of units for the retention period.
            units (RetentionPeriodUnits): The unit of time that the retention period is measured in.
     """

    number: int
    units: RetentionPeriodUnits
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        number = self.number

        units = self.units.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "units": units,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        number = d.pop("number")

        units = RetentionPeriodUnits(d.pop("units"))




        retention_period = cls(
            number=number,
            units=units,
        )


        retention_period.additional_properties = d
        return retention_period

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
