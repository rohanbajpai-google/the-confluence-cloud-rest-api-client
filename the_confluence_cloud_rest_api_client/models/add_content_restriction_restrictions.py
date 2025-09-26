from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.add_content_restriction_restrictions_user_item import AddContentRestrictionRestrictionsUserItem
  from ..models.add_content_restriction_restrictions_group_item import AddContentRestrictionRestrictionsGroupItem





T = TypeVar("T", bound="AddContentRestrictionRestrictions")



@_attrs_define
class AddContentRestrictionRestrictions:
    """ The users/groups that the restrictions will be applied to. At least one of
    `user` or `group` must be specified for this object.

        Attributes:
            user (Union[Unset, list['AddContentRestrictionRestrictionsUserItem']]): The users that the restrictions will be
                applied to. This array must
                have at least one item, otherwise it should be omitted.
            group (Union[Unset, list['AddContentRestrictionRestrictionsGroupItem']]): The groups that the restrictions will
                be applied to. This array must
                have at least one item, otherwise it should be omitted.
     """

    user: Union[Unset, list['AddContentRestrictionRestrictionsUserItem']] = UNSET
    group: Union[Unset, list['AddContentRestrictionRestrictionsGroupItem']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_content_restriction_restrictions_user_item import AddContentRestrictionRestrictionsUserItem
        from ..models.add_content_restriction_restrictions_group_item import AddContentRestrictionRestrictionsGroupItem
        user: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.user, Unset):
            user = []
            for user_item_data in self.user:
                user_item = user_item_data.to_dict()
                user.append(user_item)



        group: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.group, Unset):
            group = []
            for group_item_data in self.group:
                group_item = group_item_data.to_dict()
                group.append(group_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if user is not UNSET:
            field_dict["user"] = user
        if group is not UNSET:
            field_dict["group"] = group

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_content_restriction_restrictions_user_item import AddContentRestrictionRestrictionsUserItem
        from ..models.add_content_restriction_restrictions_group_item import AddContentRestrictionRestrictionsGroupItem
        d = dict(src_dict)
        user = []
        _user = d.pop("user", UNSET)
        for user_item_data in (_user or []):
            user_item = AddContentRestrictionRestrictionsUserItem.from_dict(user_item_data)



            user.append(user_item)


        group = []
        _group = d.pop("group", UNSET)
        for group_item_data in (_group or []):
            group_item = AddContentRestrictionRestrictionsGroupItem.from_dict(group_item_data)



            group.append(group_item)


        add_content_restriction_restrictions = cls(
            user=user,
            group=group,
        )


        add_content_restriction_restrictions.additional_properties = d
        return add_content_restriction_restrictions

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
