from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.blueprint_template import BlueprintTemplate
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="BlueprintTemplateArray")



@_attrs_define
class BlueprintTemplateArray:
    """ 
        Attributes:
            results (list['BlueprintTemplate']):
            start (int):
            limit (int):
            size (int):
            field_links (GenericLinks):
     """

    results: list['BlueprintTemplate']
    start: int
    limit: int
    size: int
    field_links: 'GenericLinks'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.blueprint_template import BlueprintTemplate
        from ..models.generic_links import GenericLinks
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        start = self.start

        limit = self.limit

        size = self.size

        field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "start": start,
            "limit": limit,
            "size": size,
            "_links": field_links,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.blueprint_template import BlueprintTemplate
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = BlueprintTemplate.from_dict(results_item_data)



            results.append(results_item)


        start = d.pop("start")

        limit = d.pop("limit")

        size = d.pop("size")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        blueprint_template_array = cls(
            results=results,
            start=start,
            limit=limit,
            size=size,
            field_links=field_links,
        )


        blueprint_template_array.additional_properties = d
        return blueprint_template_array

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
