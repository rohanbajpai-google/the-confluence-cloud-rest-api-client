from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks
  from ..models.label import Label





T = TypeVar("T", bound="LabelArray")



@_attrs_define
class LabelArray:
    """ 
        Attributes:
            results (list['Label']):
            size (int):
            start (Union[Unset, int]):
            limit (Union[Unset, int]):
            field_links (Union[Unset, GenericLinks]):
     """

    results: list['Label']
    size: int
    start: Union[Unset, int] = UNSET
    limit: Union[Unset, int] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.label import Label
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        size = self.size

        start = self.start

        limit = self.limit

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "size": size,
        })
        if start is not UNSET:
            field_dict["start"] = start
        if limit is not UNSET:
            field_dict["limit"] = limit
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.label import Label
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = Label.from_dict(results_item_data)



            results.append(results_item)


        size = d.pop("size")

        start = d.pop("start", UNSET)

        limit = d.pop("limit", UNSET)

        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        label_array = cls(
            results=results,
            size=size,
            start=start,
            limit=limit,
            field_links=field_links,
        )


        label_array.additional_properties = d
        return label_array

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
