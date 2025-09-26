from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.icon_type_0 import IconType0
  from ..models.generic_links import GenericLinks
  from ..models.user_anonymous_expandable import UserAnonymousExpandable
  from ..models.operation_check_result import OperationCheckResult





T = TypeVar("T", bound="UserAnonymous")



@_attrs_define
class UserAnonymous:
    """ 
        Attributes:
            type_ (str):
            profile_picture (Union['IconType0', None]): This object represents an icon. If used as a profilePicture, this
                may be returned as null, depending on the user's privacy setting.
            display_name (str):
            field_links (GenericLinks):
            operations (Union[Unset, list['OperationCheckResult']]):
            field_expandable (Union[Unset, UserAnonymousExpandable]):
     """

    type_: str
    profile_picture: Union['IconType0', None]
    display_name: str
    field_links: 'GenericLinks'
    operations: Union[Unset, list['OperationCheckResult']] = UNSET
    field_expandable: Union[Unset, 'UserAnonymousExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.icon_type_0 import IconType0
        from ..models.generic_links import GenericLinks
        from ..models.user_anonymous_expandable import UserAnonymousExpandable
        from ..models.operation_check_result import OperationCheckResult
        type_ = self.type_

        profile_picture: Union[None, dict[str, Any]]
        if isinstance(self.profile_picture, IconType0):
            profile_picture = self.profile_picture.to_dict()
        else:
            profile_picture = self.profile_picture

        display_name = self.display_name

        field_links = self.field_links.to_dict()

        operations: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)



        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "profilePicture": profile_picture,
            "displayName": display_name,
            "_links": field_links,
        })
        if operations is not UNSET:
            field_dict["operations"] = operations
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.icon_type_0 import IconType0
        from ..models.generic_links import GenericLinks
        from ..models.user_anonymous_expandable import UserAnonymousExpandable
        from ..models.operation_check_result import OperationCheckResult
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_profile_picture(data: object) -> Union['IconType0', None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_icon_type_0 = IconType0.from_dict(data)



                return componentsschemas_icon_type_0
            except: # noqa: E722
                pass
            return cast(Union['IconType0', None], data)

        profile_picture = _parse_profile_picture(d.pop("profilePicture"))


        display_name = d.pop("displayName")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        operations = []
        _operations = d.pop("operations", UNSET)
        for operations_item_data in (_operations or []):
            operations_item = OperationCheckResult.from_dict(operations_item_data)



            operations.append(operations_item)


        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, UserAnonymousExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = UserAnonymousExpandable.from_dict(_field_expandable)




        user_anonymous = cls(
            type_=type_,
            profile_picture=profile_picture,
            display_name=display_name,
            field_links=field_links,
            operations=operations,
            field_expandable=field_expandable,
        )


        user_anonymous.additional_properties = d
        return user_anonymous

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
