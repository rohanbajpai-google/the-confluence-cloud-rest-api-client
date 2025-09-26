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
  from ..models.web_resource_dependencies_expandable_uris_type_1 import WebResourceDependenciesExpandableUrisType1





T = TypeVar("T", bound="WebResourceDependenciesExpandable")



@_attrs_define
class WebResourceDependenciesExpandable:
    """ 
        Attributes:
            uris (Union['WebResourceDependenciesExpandableUrisType1', Unset, str]):
     """

    uris: Union['WebResourceDependenciesExpandableUrisType1', Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies_expandable_uris_type_1 import WebResourceDependenciesExpandableUrisType1
        uris: Union[Unset, dict[str, Any], str]
        if isinstance(self.uris, Unset):
            uris = UNSET
        elif isinstance(self.uris, WebResourceDependenciesExpandableUrisType1):
            uris = self.uris.to_dict()
        else:
            uris = self.uris


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if uris is not UNSET:
            field_dict["uris"] = uris

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_resource_dependencies_expandable_uris_type_1 import WebResourceDependenciesExpandableUrisType1
        d = dict(src_dict)
        def _parse_uris(data: object) -> Union['WebResourceDependenciesExpandableUrisType1', Unset, str]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                uris_type_1 = WebResourceDependenciesExpandableUrisType1.from_dict(data)



                return uris_type_1
            except: # noqa: E722
                pass
            return cast(Union['WebResourceDependenciesExpandableUrisType1', Unset, str], data)

        uris = _parse_uris(d.pop("uris", UNSET))


        web_resource_dependencies_expandable = cls(
            uris=uris,
        )


        web_resource_dependencies_expandable.additional_properties = d
        return web_resource_dependencies_expandable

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
