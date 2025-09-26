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
  from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0
  from ..models.space_permission_create import SpacePermissionCreate





T = TypeVar("T", bound="SpaceCreate")



@_attrs_define
class SpaceCreate:
    """ This is the request object used when creating a new space.

        Attributes:
            name (str): The name of the new space.
            key (Union[Unset, str]): The key for the new space. Format: See [Space
                keys](https://confluence.atlassian.com/x/lqNMMQ). If `alias` is not provided, this is required.
            alias (Union[Unset, str]): This field will be used as the new identifier for the space in confluence page URLs.
                If the property is not provided the alias will be the provided key.
                This property is experimental and may be changed or removed in the future.
            description (Union['SpaceDescriptionCreateType0', None, Unset]): The description of the new/updated space. Note,
                only the 'plain' representation
                can be used for the description when creating or updating a space.
            permissions (Union[None, Unset, list['SpacePermissionCreate']]): The permissions for the new space. If no
                permissions are provided, the
                [Confluence default space permissions](https://confluence.atlassian.com/x/UAgzKw#CreateaSpace-Spacepermissions)
                are applied. Note that if permissions are provided, the space is
                created with only the provided set of permissions, not
                including the default space permissions. Space permissions
                can be modified after creation using the space permissions
                endpoints, and a private space can be created using the
                create private space endpoint.
     """

    name: str
    key: Union[Unset, str] = UNSET
    alias: Union[Unset, str] = UNSET
    description: Union['SpaceDescriptionCreateType0', None, Unset] = UNSET
    permissions: Union[None, Unset, list['SpacePermissionCreate']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0
        from ..models.space_permission_create import SpacePermissionCreate
        name = self.name

        key = self.key

        alias = self.alias

        description: Union[None, Unset, dict[str, Any]]
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, SpaceDescriptionCreateType0):
            description = self.description.to_dict()
        else:
            description = self.description

        permissions: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.permissions, Unset):
            permissions = UNSET
        elif isinstance(self.permissions, list):
            permissions = []
            for permissions_type_0_item_data in self.permissions:
                permissions_type_0_item = permissions_type_0_item_data.to_dict()
                permissions.append(permissions_type_0_item)


        else:
            permissions = self.permissions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
        })
        if key is not UNSET:
            field_dict["key"] = key
        if alias is not UNSET:
            field_dict["alias"] = alias
        if description is not UNSET:
            field_dict["description"] = description
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0
        from ..models.space_permission_create import SpacePermissionCreate
        d = dict(src_dict)
        name = d.pop("name")

        key = d.pop("key", UNSET)

        alias = d.pop("alias", UNSET)

        def _parse_description(data: object) -> Union['SpaceDescriptionCreateType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_space_description_create_type_0 = SpaceDescriptionCreateType0.from_dict(data)



                return componentsschemas_space_description_create_type_0
            except: # noqa: E722
                pass
            return cast(Union['SpaceDescriptionCreateType0', None, Unset], data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_permissions(data: object) -> Union[None, Unset, list['SpacePermissionCreate']]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permissions_type_0 = []
                _permissions_type_0 = data
                for permissions_type_0_item_data in (_permissions_type_0):
                    permissions_type_0_item = SpacePermissionCreate.from_dict(permissions_type_0_item_data)



                    permissions_type_0.append(permissions_type_0_item)

                return permissions_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, list['SpacePermissionCreate']], data)

        permissions = _parse_permissions(d.pop("permissions", UNSET))


        space_create = cls(
            name=name,
            key=key,
            alias=alias,
            description=description,
            permissions=permissions,
        )


        space_create.additional_properties = d
        return space_create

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
