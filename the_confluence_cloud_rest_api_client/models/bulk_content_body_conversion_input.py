from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_body_conversion_input import ContentBodyConversionInput





T = TypeVar("T", bound="BulkContentBodyConversionInput")



@_attrs_define
class BulkContentBodyConversionInput:
    """ 
        Attributes:
            conversion_inputs (Union[Unset, list['ContentBodyConversionInput']]):
     """

    conversion_inputs: Union[Unset, list['ContentBodyConversionInput']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_body_conversion_input import ContentBodyConversionInput
        conversion_inputs: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.conversion_inputs, Unset):
            conversion_inputs = []
            for conversion_inputs_item_data in self.conversion_inputs:
                conversion_inputs_item = conversion_inputs_item_data.to_dict()
                conversion_inputs.append(conversion_inputs_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if conversion_inputs is not UNSET:
            field_dict["conversionInputs"] = conversion_inputs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_body_conversion_input import ContentBodyConversionInput
        d = dict(src_dict)
        conversion_inputs = []
        _conversion_inputs = d.pop("conversionInputs", UNSET)
        for conversion_inputs_item_data in (_conversion_inputs or []):
            conversion_inputs_item = ContentBodyConversionInput.from_dict(conversion_inputs_item_data)



            conversion_inputs.append(conversion_inputs_item)


        bulk_content_body_conversion_input = cls(
            conversion_inputs=conversion_inputs,
        )


        bulk_content_body_conversion_input.additional_properties = d
        return bulk_content_body_conversion_input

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
