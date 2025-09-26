from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.web_resource_dependencies_tags_expandable import WebResourceDependenciesTagsExpandable





T = TypeVar("T", bound="WebResourceDependenciesTags")



@_attrs_define
class WebResourceDependenciesTags:
    """ 
        Attributes:
            all_ (Union[Unset, str]):
            css (Union[Unset, str]):
            data (Union[Unset, str]):
            js (Union[Unset, str]):
            field_expandable (Union[Unset, WebResourceDependenciesTagsExpandable]):
     """

    all_: Union[Unset, str] = UNSET
    css: Union[Unset, str] = UNSET
    data: Union[Unset, str] = UNSET
    js: Union[Unset, str] = UNSET
    field_expandable: Union[Unset, 'WebResourceDependenciesTagsExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies_tags_expandable import WebResourceDependenciesTagsExpandable
        all_ = self.all_

        css = self.css

        data = self.data

        js = self.js

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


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
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_resource_dependencies_tags_expandable import WebResourceDependenciesTagsExpandable
        d = dict(src_dict)
        all_ = d.pop("all", UNSET)

        css = d.pop("css", UNSET)

        data = d.pop("data", UNSET)

        js = d.pop("js", UNSET)

        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, WebResourceDependenciesTagsExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = WebResourceDependenciesTagsExpandable.from_dict(_field_expandable)




        web_resource_dependencies_tags = cls(
            all_=all_,
            css=css,
            data=data,
            js=js,
            field_expandable=field_expandable,
        )


        web_resource_dependencies_tags.additional_properties = d
        return web_resource_dependencies_tags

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
