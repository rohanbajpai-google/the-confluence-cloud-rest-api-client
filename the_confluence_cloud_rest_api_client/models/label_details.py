from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.labeled_content_page_response import LabeledContentPageResponse
  from ..models.label import Label





T = TypeVar("T", bound="LabelDetails")



@_attrs_define
class LabelDetails:
    """ 
        Attributes:
            label (Label):
            associated_contents (Union[Unset, LabeledContentPageResponse]):
     """

    label: 'Label'
    associated_contents: Union[Unset, 'LabeledContentPageResponse'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.labeled_content_page_response import LabeledContentPageResponse
        from ..models.label import Label
        label = self.label.to_dict()

        associated_contents: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.associated_contents, Unset):
            associated_contents = self.associated_contents.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "label": label,
        })
        if associated_contents is not UNSET:
            field_dict["associatedContents"] = associated_contents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.labeled_content_page_response import LabeledContentPageResponse
        from ..models.label import Label
        d = dict(src_dict)
        label = Label.from_dict(d.pop("label"))




        _associated_contents = d.pop("associatedContents", UNSET)
        associated_contents: Union[Unset, LabeledContentPageResponse]
        if isinstance(_associated_contents,  Unset):
            associated_contents = UNSET
        else:
            associated_contents = LabeledContentPageResponse.from_dict(_associated_contents)




        label_details = cls(
            label=label,
            associated_contents=associated_contents,
        )


        label_details.additional_properties = d
        return label_details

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
