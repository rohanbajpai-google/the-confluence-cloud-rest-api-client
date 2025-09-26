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
  from ..models.operation_check_result import OperationCheckResult
  from ..models.watch_user_personal_space_type_0 import WatchUserPersonalSpaceType0
  from ..models.user_details import UserDetails





T = TypeVar("T", bound="WatchUser")



@_attrs_define
class WatchUser:
    """ This essentially the same as the `User` object, but no `_links` property and
    no `_expandable` property (therefore, different required fields).

        Attributes:
            type_ (str):
            account_id (Union[None, str]): The account ID of the user, which uniquely identifies the user across all
                Atlassian products.
                For example, `384093:32b4d9w0-f6a5-3535-11a3-9c8c88d10192`.
            profile_picture (Union['IconType0', None]): This object represents an icon. If used as a profilePicture, this
                may be returned as null, depending on the user's privacy setting.
            display_name (str):
            operations (Union[None, list['OperationCheckResult']]):
            external_collaborator (bool):
            is_guest (Union[None, bool]):
            is_external_collaborator (bool):
            account_type (str):
            email (str):
            public_name (str):
            personal_space (Union['WatchUserPersonalSpaceType0', None]):
            username (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
            user_key (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
            time_zone (Union[None, Unset, str]):
            details (Union[Unset, UserDetails]):
     """

    type_: str
    account_id: Union[None, str]
    profile_picture: Union['IconType0', None]
    display_name: str
    operations: Union[None, list['OperationCheckResult']]
    external_collaborator: bool
    is_guest: Union[None, bool]
    is_external_collaborator: bool
    account_type: str
    email: str
    public_name: str
    personal_space: Union['WatchUserPersonalSpaceType0', None]
    username: Union[None, Unset, str] = UNSET
    user_key: Union[None, Unset, str] = UNSET
    time_zone: Union[None, Unset, str] = UNSET
    details: Union[Unset, 'UserDetails'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.icon_type_0 import IconType0
        from ..models.operation_check_result import OperationCheckResult
        from ..models.watch_user_personal_space_type_0 import WatchUserPersonalSpaceType0
        from ..models.user_details import UserDetails
        type_ = self.type_

        account_id: Union[None, str]
        account_id = self.account_id

        profile_picture: Union[None, dict[str, Any]]
        if isinstance(self.profile_picture, IconType0):
            profile_picture = self.profile_picture.to_dict()
        else:
            profile_picture = self.profile_picture

        display_name = self.display_name

        operations: Union[None, list[dict[str, Any]]]
        if isinstance(self.operations, list):
            operations = []
            for operations_type_0_item_data in self.operations:
                operations_type_0_item = operations_type_0_item_data.to_dict()
                operations.append(operations_type_0_item)


        else:
            operations = self.operations

        external_collaborator = self.external_collaborator

        is_guest: Union[None, bool]
        is_guest = self.is_guest

        is_external_collaborator = self.is_external_collaborator

        account_type = self.account_type

        email = self.email

        public_name = self.public_name

        personal_space: Union[None, dict[str, Any]]
        if isinstance(self.personal_space, WatchUserPersonalSpaceType0):
            personal_space = self.personal_space.to_dict()
        else:
            personal_space = self.personal_space

        username: Union[None, Unset, str]
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        user_key: Union[None, Unset, str]
        if isinstance(self.user_key, Unset):
            user_key = UNSET
        else:
            user_key = self.user_key

        time_zone: Union[None, Unset, str]
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        details: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "accountId": account_id,
            "profilePicture": profile_picture,
            "displayName": display_name,
            "operations": operations,
            "externalCollaborator": external_collaborator,
            "isGuest": is_guest,
            "isExternalCollaborator": is_external_collaborator,
            "accountType": account_type,
            "email": email,
            "publicName": public_name,
            "personalSpace": personal_space,
        })
        if username is not UNSET:
            field_dict["username"] = username
        if user_key is not UNSET:
            field_dict["userKey"] = user_key
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.icon_type_0 import IconType0
        from ..models.operation_check_result import OperationCheckResult
        from ..models.watch_user_personal_space_type_0 import WatchUserPersonalSpaceType0
        from ..models.user_details import UserDetails
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_account_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_id = _parse_account_id(d.pop("accountId"))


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

        def _parse_operations(data: object) -> Union[None, list['OperationCheckResult']]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                operations_type_0 = []
                _operations_type_0 = data
                for operations_type_0_item_data in (_operations_type_0):
                    operations_type_0_item = OperationCheckResult.from_dict(operations_type_0_item_data)



                    operations_type_0.append(operations_type_0_item)

                return operations_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, list['OperationCheckResult']], data)

        operations = _parse_operations(d.pop("operations"))


        external_collaborator = d.pop("externalCollaborator")

        def _parse_is_guest(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        is_guest = _parse_is_guest(d.pop("isGuest"))


        is_external_collaborator = d.pop("isExternalCollaborator")

        account_type = d.pop("accountType")

        email = d.pop("email")

        public_name = d.pop("publicName")

        def _parse_personal_space(data: object) -> Union['WatchUserPersonalSpaceType0', None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                personal_space_type_0 = WatchUserPersonalSpaceType0.from_dict(data)



                return personal_space_type_0
            except: # noqa: E722
                pass
            return cast(Union['WatchUserPersonalSpaceType0', None], data)

        personal_space = _parse_personal_space(d.pop("personalSpace"))


        def _parse_username(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        username = _parse_username(d.pop("username", UNSET))


        def _parse_user_key(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        user_key = _parse_user_key(d.pop("userKey", UNSET))


        def _parse_time_zone(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))


        _details = d.pop("details", UNSET)
        details: Union[Unset, UserDetails]
        if isinstance(_details,  Unset):
            details = UNSET
        else:
            details = UserDetails.from_dict(_details)




        watch_user = cls(
            type_=type_,
            account_id=account_id,
            profile_picture=profile_picture,
            display_name=display_name,
            operations=operations,
            external_collaborator=external_collaborator,
            is_guest=is_guest,
            is_external_collaborator=is_external_collaborator,
            account_type=account_type,
            email=email,
            public_name=public_name,
            personal_space=personal_space,
            username=username,
            user_key=user_key,
            time_zone=time_zone,
            details=details,
        )


        watch_user.additional_properties = d
        return watch_user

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
