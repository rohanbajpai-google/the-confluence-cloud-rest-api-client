from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="CopyPageHierarchyTitleOptions")



@_attrs_define
class CopyPageHierarchyTitleOptions:
    """ Required for copying page in the same space.

        Attributes:
            prefix (Union[Unset, str]):
            replace (Union[Unset, str]):
            search (Union[Unset, str]):
     """

    prefix: Union[Unset, str] = UNSET
    replace: Union[Unset, str] = UNSET
    search: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        replace = self.replace

        search = self.search


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if replace is not UNSET:
            field_dict["replace"] = replace
        if search is not UNSET:
            field_dict["search"] = search

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix", UNSET)

        replace = d.pop("replace", UNSET)

        search = d.pop("search", UNSET)

        copy_page_hierarchy_title_options = cls(
            prefix=prefix,
            replace=replace,
            search=search,
        )


        copy_page_hierarchy_title_options.additional_properties = d
        return copy_page_hierarchy_title_options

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
