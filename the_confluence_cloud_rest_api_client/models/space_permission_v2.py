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
  from ..models.permission_subject import PermissionSubject
  from ..models.space_permission_v2_operation import SpacePermissionV2Operation





T = TypeVar("T", bound="SpacePermissionV2")



@_attrs_define
class SpacePermissionV2:
    """ This object represents a single space permission. Permissions consist of
    at least one operation object with an accompanying subjects object.

    The following combinations of `operation.key` and `operation.target` values are
    valid for the `operation` object:
    ``` bash
    'create': 'page', 'blogpost', 'comment', 'attachment'
    'read': 'space'
    'delete': 'page', 'blogpost', 'comment', 'attachment', 'space'
    'export': 'space'
    'administer': 'space'
    'archive': 'page'
    'restrict_content': 'space'
    ```

    For example, to enable Delete Own permission, set the `operation` object to the following:
    ```
    "operation": {
        "key": "delete",
        "target": "space"
    }
    ```
    To enable Add/Delete Restrictions permissions, set the `operation` object to the following:
    ```
    "operation": {
        "key": "restrict_content",
        "target": "space"
    }
    ```

        Attributes:
            id (int):
            subject (PermissionSubject): The user or group that the permission applies to.
            operation (SpacePermissionV2Operation):
            field_links (Union[Unset, GenericLinks]):
     """

    id: int
    subject: 'PermissionSubject'
    operation: 'SpacePermissionV2Operation'
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.permission_subject import PermissionSubject
        from ..models.space_permission_v2_operation import SpacePermissionV2Operation
        id = self.id

        subject = self.subject.to_dict()

        operation = self.operation.to_dict()

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "subject": subject,
            "operation": operation,
        })
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.permission_subject import PermissionSubject
        from ..models.space_permission_v2_operation import SpacePermissionV2Operation
        d = dict(src_dict)
        id = d.pop("id")

        subject = PermissionSubject.from_dict(d.pop("subject"))




        operation = SpacePermissionV2Operation.from_dict(d.pop("operation"))




        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        space_permission_v2 = cls(
            id=id,
            subject=subject,
            operation=operation,
            field_links=field_links,
        )


        space_permission_v2.additional_properties = d
        return space_permission_v2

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
