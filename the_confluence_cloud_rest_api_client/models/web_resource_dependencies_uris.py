from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.web_resource_dependencies_uris_expandable import WebResourceDependenciesUrisExpandable





T = TypeVar("T", bound="WebResourceDependenciesUris")



@_attrs_define
class WebResourceDependenciesUris:
    """ 
        Attributes:
            all_ (Union[Unset, list[str], str]):
            css (Union[Unset, list[str], str]):
            js (Union[Unset, list[str], str]):
            field_expandable (Union[Unset, WebResourceDependenciesUrisExpandable]):
     """

    all_: Union[Unset, list[str], str] = UNSET
    css: Union[Unset, list[str], str] = UNSET
    js: Union[Unset, list[str], str] = UNSET
    field_expandable: Union[Unset, 'WebResourceDependenciesUrisExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies_uris_expandable import WebResourceDependenciesUrisExpandable
        all_: Union[Unset, list[str], str]
        if isinstance(self.all_, Unset):
            all_ = UNSET
        elif isinstance(self.all_, list):
            all_ = self.all_


        else:
            all_ = self.all_

        css: Union[Unset, list[str], str]
        if isinstance(self.css, Unset):
            css = UNSET
        elif isinstance(self.css, list):
            css = self.css


        else:
            css = self.css

        js: Union[Unset, list[str], str]
        if isinstance(self.js, Unset):
            js = UNSET
        elif isinstance(self.js, list):
            js = self.js


        else:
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
        if js is not UNSET:
            field_dict["js"] = js
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_resource_dependencies_uris_expandable import WebResourceDependenciesUrisExpandable
        d = dict(src_dict)
        def _parse_all_(data: object) -> Union[Unset, list[str], str]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                all_type_0 = cast(list[str], data)

                return all_type_0
            except: # noqa: E722
                pass
            return cast(Union[Unset, list[str], str], data)

        all_ = _parse_all_(d.pop("all", UNSET))


        def _parse_css(data: object) -> Union[Unset, list[str], str]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                css_type_0 = cast(list[str], data)

                return css_type_0
            except: # noqa: E722
                pass
            return cast(Union[Unset, list[str], str], data)

        css = _parse_css(d.pop("css", UNSET))


        def _parse_js(data: object) -> Union[Unset, list[str], str]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                js_type_0 = cast(list[str], data)

                return js_type_0
            except: # noqa: E722
                pass
            return cast(Union[Unset, list[str], str], data)

        js = _parse_js(d.pop("js", UNSET))


        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, WebResourceDependenciesUrisExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = WebResourceDependenciesUrisExpandable.from_dict(_field_expandable)




        web_resource_dependencies_uris = cls(
            all_=all_,
            css=css,
            js=js,
            field_expandable=field_expandable,
        )


        web_resource_dependencies_uris.additional_properties = d
        return web_resource_dependencies_uris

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
