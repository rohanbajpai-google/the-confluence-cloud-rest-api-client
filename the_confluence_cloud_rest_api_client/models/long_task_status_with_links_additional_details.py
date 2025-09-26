from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="LongTaskStatusWithLinksAdditionalDetails")



@_attrs_define
class LongTaskStatusWithLinksAdditionalDetails:
    """ 
        Attributes:
            destination_id (Union[None, Unset, str]):
            destination_url (Union[Unset, str]):
            total_page_need_to_copy (Union[Unset, int]):
            additional_properties (Union[Unset, str]):
     """

    destination_id: Union[None, Unset, str] = UNSET
    destination_url: Union[Unset, str] = UNSET
    total_page_need_to_copy: Union[Unset, int] = UNSET
    additional_properties: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        destination_id: Union[None, Unset, str]
        if isinstance(self.destination_id, Unset):
            destination_id = UNSET
        else:
            destination_id = self.destination_id

        destination_url = self.destination_url

        total_page_need_to_copy = self.total_page_need_to_copy

        additional_properties = self.additional_properties


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if destination_id is not UNSET:
            field_dict["destinationId"] = destination_id
        if destination_url is not UNSET:
            field_dict["destinationUrl"] = destination_url
        if total_page_need_to_copy is not UNSET:
            field_dict["totalPageNeedToCopy"] = total_page_need_to_copy
        if additional_properties is not UNSET:
            field_dict["additionalProperties"] = additional_properties

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_destination_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        destination_id = _parse_destination_id(d.pop("destinationId", UNSET))


        destination_url = d.pop("destinationUrl", UNSET)

        total_page_need_to_copy = d.pop("totalPageNeedToCopy", UNSET)

        additional_properties = d.pop("additionalProperties", UNSET)

        long_task_status_with_links_additional_details = cls(
            destination_id=destination_id,
            destination_url=destination_url,
            total_page_need_to_copy=total_page_need_to_copy,
            additional_properties=additional_properties,
        )


        long_task_status_with_links_additional_details.additional_properties = d
        return long_task_status_with_links_additional_details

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
