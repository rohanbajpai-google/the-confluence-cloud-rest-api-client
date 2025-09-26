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





T = TypeVar("T", bound="ContentStateSettings")



@_attrs_define
class ContentStateSettings:
    """ 
        Attributes:
            content_states_allowed (bool): Whether users can place any content states on content
            custom_content_states_allowed (bool): Whether users can place their custom states on content
            space_content_states_allowed (bool): Whether users can place space suggested states on content
            space_content_states (Union[Unset, list['ContentState']]): space suggested content states that users can choose
                from
     """

    content_states_allowed: bool
    custom_content_states_allowed: bool
    space_content_states_allowed: bool
    space_content_states: Union[Unset, list['ContentState']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_state import ContentState
        content_states_allowed = self.content_states_allowed

        custom_content_states_allowed = self.custom_content_states_allowed

        space_content_states_allowed = self.space_content_states_allowed

        space_content_states: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.space_content_states, Unset):
            space_content_states = []
            for space_content_states_item_data in self.space_content_states:
                space_content_states_item = space_content_states_item_data.to_dict()
                space_content_states.append(space_content_states_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "contentStatesAllowed": content_states_allowed,
            "customContentStatesAllowed": custom_content_states_allowed,
            "spaceContentStatesAllowed": space_content_states_allowed,
        })
        if space_content_states is not UNSET:
            field_dict["spaceContentStates"] = space_content_states

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_state import ContentState
        d = dict(src_dict)
        content_states_allowed = d.pop("contentStatesAllowed")

        custom_content_states_allowed = d.pop("customContentStatesAllowed")

        space_content_states_allowed = d.pop("spaceContentStatesAllowed")

        space_content_states = []
        _space_content_states = d.pop("spaceContentStates", UNSET)
        for space_content_states_item_data in (_space_content_states or []):
            space_content_states_item = ContentState.from_dict(space_content_states_item_data)



            space_content_states.append(space_content_states_item)


        content_state_settings = cls(
            content_states_allowed=content_states_allowed,
            custom_content_states_allowed=custom_content_states_allowed,
            space_content_states_allowed=space_content_states_allowed,
            space_content_states=space_content_states,
        )


        content_state_settings.additional_properties = d
        return content_state_settings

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
