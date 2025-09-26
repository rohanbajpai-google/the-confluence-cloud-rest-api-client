from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks
  from ..models.message import Message





T = TypeVar("T", bound="PermissionCheckResponse")



@_attrs_define
class PermissionCheckResponse:
    """ This object represents the response for the content permission check API. If the user or group does not have
    permissions, the following errors may be returned:

    - Group does not have permission to the space
    - Group does not have permission to the content
    - User is not allowed to use Confluence
    - User does not have permission to the space
    - User does not have permission to the content
    - Anonymous users are not allowed to use Confluence
    - Anonymous user does not have permission to the space
    - Anonymous user does not have permission to the content

        Attributes:
            has_permission (bool):
            errors (Union[Unset, list['Message']]):
            field_links (Union[Unset, GenericLinks]):
     """

    has_permission: bool
    errors: Union[Unset, list['Message']] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.message import Message
        has_permission = self.has_permission

        errors: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)



        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hasPermission": has_permission,
        })
        if errors is not UNSET:
            field_dict["errors"] = errors
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.message import Message
        d = dict(src_dict)
        has_permission = d.pop("hasPermission")

        errors = []
        _errors = d.pop("errors", UNSET)
        for errors_item_data in (_errors or []):
            errors_item = Message.from_dict(errors_item_data)



            errors.append(errors_item)


        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        permission_check_response = cls(
            has_permission=has_permission,
            errors=errors,
            field_links=field_links,
        )


        permission_check_response.additional_properties = d
        return permission_check_response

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
