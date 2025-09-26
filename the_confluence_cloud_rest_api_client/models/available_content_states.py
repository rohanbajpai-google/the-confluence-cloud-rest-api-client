from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.content_state import ContentState





T = TypeVar("T", bound="AvailableContentStates")



@_attrs_define
class AvailableContentStates:
    """ 
        Attributes:
            space_content_states (list['ContentState']): Space suggested content states that can be used in the space.
                This list can be empty if there are no space content states defined in the space or if space content states are
                disabled in the space.
                All spaces start with 4 default space content states, and this can be modified in the UI under space settings.
            custom_content_states (list['ContentState']): Custom content states that can be used by the user on the content
                of this call.
                This list can be empty if there are no custom content states defined by the user or if custom content states are
                disabled in the space of the content.
                This will at most have 3 of the most recently published content states.
                Only the calling user has access to place these states on content, but all users can see these states once they
                are placed.
     """

    space_content_states: list['ContentState']
    custom_content_states: list['ContentState']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_state import ContentState
        space_content_states = []
        for space_content_states_item_data in self.space_content_states:
            space_content_states_item = space_content_states_item_data.to_dict()
            space_content_states.append(space_content_states_item)



        custom_content_states = []
        for custom_content_states_item_data in self.custom_content_states:
            custom_content_states_item = custom_content_states_item_data.to_dict()
            custom_content_states.append(custom_content_states_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "spaceContentStates": space_content_states,
            "customContentStates": custom_content_states,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_state import ContentState
        d = dict(src_dict)
        space_content_states = []
        _space_content_states = d.pop("spaceContentStates")
        for space_content_states_item_data in (_space_content_states):
            space_content_states_item = ContentState.from_dict(space_content_states_item_data)



            space_content_states.append(space_content_states_item)


        custom_content_states = []
        _custom_content_states = d.pop("customContentStates")
        for custom_content_states_item_data in (_custom_content_states):
            custom_content_states_item = ContentState.from_dict(custom_content_states_item_data)



            custom_content_states.append(custom_content_states_item)


        available_content_states = cls(
            space_content_states=space_content_states,
            custom_content_states=custom_content_states,
        )


        available_content_states.additional_properties = d
        return available_content_states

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
