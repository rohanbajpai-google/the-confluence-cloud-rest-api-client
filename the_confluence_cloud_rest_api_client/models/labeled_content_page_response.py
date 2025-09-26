from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.labeled_content import LabeledContent





T = TypeVar("T", bound="LabeledContentPageResponse")



@_attrs_define
class LabeledContentPageResponse:
    """ 
        Attributes:
            results (list['LabeledContent']):
            size (int):
            start (Union[Unset, int]):
            limit (Union[Unset, int]):
     """

    results: list['LabeledContent']
    size: int
    start: Union[Unset, int] = UNSET
    limit: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.labeled_content import LabeledContent
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        size = self.size

        start = self.start

        limit = self.limit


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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.labeled_content import LabeledContent
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = LabeledContent.from_dict(results_item_data)



            results.append(results_item)


        size = d.pop("size")

        start = d.pop("start", UNSET)

        limit = d.pop("limit", UNSET)

        labeled_content_page_response = cls(
            results=results,
            size=size,
            start=start,
            limit=limit,
        )


        labeled_content_page_response.additional_properties = d
        return labeled_content_page_response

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
