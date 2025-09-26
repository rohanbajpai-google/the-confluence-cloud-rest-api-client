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
  from ..models.group import Group





T = TypeVar("T", bound="GroupArrayWithLinks")



@_attrs_define
class GroupArrayWithLinks:
    """ Same as GroupArray but with `_links` property.

        Attributes:
            results (list['Group']):
            start (int):
            limit (int):
            size (int):
            field_links (GenericLinks):
            total_size (Union[Unset, int]): This property will return total count of the objects before pagination is
                applied.
                This value is returned if `shouldReturnTotalSize` is set to `true`. Default: 0.
     """

    results: list['Group']
    start: int
    limit: int
    size: int
    field_links: 'GenericLinks'
    total_size: Union[Unset, int] = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.group import Group
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        start = self.start

        limit = self.limit

        size = self.size

        field_links = self.field_links.to_dict()

        total_size = self.total_size


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "start": start,
            "limit": limit,
            "size": size,
            "_links": field_links,
        })
        if total_size is not UNSET:
            field_dict["totalSize"] = total_size

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.group import Group
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = Group.from_dict(results_item_data)



            results.append(results_item)


        start = d.pop("start")

        limit = d.pop("limit")

        size = d.pop("size")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        total_size = d.pop("totalSize", UNSET)

        group_array_with_links = cls(
            results=results,
            start=start,
            limit=limit,
            size=size,
            field_links=field_links,
            total_size=total_size,
        )


        group_array_with_links.additional_properties = d
        return group_array_with_links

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
