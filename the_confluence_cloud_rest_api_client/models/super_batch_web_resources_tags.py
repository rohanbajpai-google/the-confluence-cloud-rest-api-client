from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="SuperBatchWebResourcesTags")



@_attrs_define
class SuperBatchWebResourcesTags:
    """ 
        Attributes:
            all_ (Union[Unset, str]):
            css (Union[Unset, str]):
            data (Union[Unset, str]):
            js (Union[Unset, str]):
     """

    all_: Union[Unset, str] = UNSET
    css: Union[Unset, str] = UNSET
    data: Union[Unset, str] = UNSET
    js: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        all_ = self.all_

        css = self.css

        data = self.data

        js = self.js


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if all_ is not UNSET:
            field_dict["all"] = all_
        if css is not UNSET:
            field_dict["css"] = css
        if data is not UNSET:
            field_dict["data"] = data
        if js is not UNSET:
            field_dict["js"] = js

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        all_ = d.pop("all", UNSET)

        css = d.pop("css", UNSET)

        data = d.pop("data", UNSET)

        js = d.pop("js", UNSET)

        super_batch_web_resources_tags = cls(
            all_=all_,
            css=css,
            data=data,
            js=js,
        )


        super_batch_web_resources_tags.additional_properties = d
        return super_batch_web_resources_tags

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
