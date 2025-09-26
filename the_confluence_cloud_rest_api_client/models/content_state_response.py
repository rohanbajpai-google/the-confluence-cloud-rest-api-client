from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_state import ContentState





T = TypeVar("T", bound="ContentStateResponse")



@_attrs_define
class ContentStateResponse:
    """ 
        Attributes:
            content_state (Union[Unset, ContentState]):
            last_updated (Union[Unset, str]): Timestamp of last publish event where content state changed
     """

    content_state: Union[Unset, 'ContentState'] = UNSET
    last_updated: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_state import ContentState
        content_state: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.content_state, Unset):
            content_state = self.content_state.to_dict()

        last_updated = self.last_updated


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if content_state is not UNSET:
            field_dict["contentState"] = content_state
        if last_updated is not UNSET:
            field_dict["lastUpdated"] = last_updated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_state import ContentState
        d = dict(src_dict)
        _content_state = d.pop("contentState", UNSET)
        content_state: Union[Unset, ContentState]
        if isinstance(_content_state,  Unset):
            content_state = UNSET
        else:
            content_state = ContentState.from_dict(_content_state)




        last_updated = d.pop("lastUpdated", UNSET)

        content_state_response = cls(
            content_state=content_state,
            last_updated=last_updated,
        )


        content_state_response.additional_properties = d
        return content_state_response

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
