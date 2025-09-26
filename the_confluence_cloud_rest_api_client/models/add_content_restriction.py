from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_content_restriction_operation import AddContentRestrictionOperation
from typing import cast

if TYPE_CHECKING:
  from ..models.add_content_restriction_restrictions import AddContentRestrictionRestrictions





T = TypeVar("T", bound="AddContentRestriction")



@_attrs_define
class AddContentRestriction:
    """ 
        Attributes:
            operation (AddContentRestrictionOperation): The restriction operation applied to content.
            restrictions (AddContentRestrictionRestrictions): The users/groups that the restrictions will be applied to. At
                least one of
                `user` or `group` must be specified for this object.
     """

    operation: AddContentRestrictionOperation
    restrictions: 'AddContentRestrictionRestrictions'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.add_content_restriction_restrictions import AddContentRestrictionRestrictions
        operation = self.operation.value

        restrictions = self.restrictions.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "operation": operation,
            "restrictions": restrictions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_content_restriction_restrictions import AddContentRestrictionRestrictions
        d = dict(src_dict)
        operation = AddContentRestrictionOperation(d.pop("operation"))




        restrictions = AddContentRestrictionRestrictions.from_dict(d.pop("restrictions"))




        add_content_restriction = cls(
            operation=operation,
            restrictions=restrictions,
        )


        add_content_restriction.additional_properties = d
        return add_content_restriction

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
