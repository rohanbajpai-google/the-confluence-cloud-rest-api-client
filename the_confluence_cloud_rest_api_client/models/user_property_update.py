from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.user_property_update_value import UserPropertyUpdateValue





T = TypeVar("T", bound="UserPropertyUpdate")



@_attrs_define
class UserPropertyUpdate:
    """ 
        Attributes:
            value (UserPropertyUpdateValue): The value of the user property.
     """

    value: 'UserPropertyUpdateValue'





    def to_dict(self) -> dict[str, Any]:
        from ..models.user_property_update_value import UserPropertyUpdateValue
        value = self.value.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "value": value,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_property_update_value import UserPropertyUpdateValue
        d = dict(src_dict)
        value = UserPropertyUpdateValue.from_dict(d.pop("value"))




        user_property_update = cls(
            value=value,
        )

        return user_property_update

