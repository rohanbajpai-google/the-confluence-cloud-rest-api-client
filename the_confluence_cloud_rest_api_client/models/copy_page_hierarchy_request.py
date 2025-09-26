from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.copy_page_hierarchy_title_options import CopyPageHierarchyTitleOptions





T = TypeVar("T", bound="CopyPageHierarchyRequest")



@_attrs_define
class CopyPageHierarchyRequest:
    """ 
        Attributes:
            destination_page_id (str):
            copy_attachments (Union[Unset, bool]): If set to `true`, attachments are copied to the destination page.
                Default: False.
            copy_permissions (Union[Unset, bool]): If set to `true`, page permissions are copied to the destination page.
                Default: False.
            copy_properties (Union[Unset, bool]): If set to `true`, content properties are copied to the destination page.
                Default: False.
            copy_labels (Union[Unset, bool]): If set to `true`, labels are copied to the destination page. Default: False.
            copy_custom_contents (Union[Unset, bool]): If set to `true`, custom contents are copied to the destination page.
                Default: False.
            copy_descendants (Union[Unset, bool]): If set to `true`, descendants are copied to the destination page.
                Default: True.
            title_options (Union[Unset, CopyPageHierarchyTitleOptions]): Required for copying page in the same space.
     """

    destination_page_id: str
    copy_attachments: Union[Unset, bool] = False
    copy_permissions: Union[Unset, bool] = False
    copy_properties: Union[Unset, bool] = False
    copy_labels: Union[Unset, bool] = False
    copy_custom_contents: Union[Unset, bool] = False
    copy_descendants: Union[Unset, bool] = True
    title_options: Union[Unset, 'CopyPageHierarchyTitleOptions'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.copy_page_hierarchy_title_options import CopyPageHierarchyTitleOptions
        destination_page_id = self.destination_page_id

        copy_attachments = self.copy_attachments

        copy_permissions = self.copy_permissions

        copy_properties = self.copy_properties

        copy_labels = self.copy_labels

        copy_custom_contents = self.copy_custom_contents

        copy_descendants = self.copy_descendants

        title_options: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.title_options, Unset):
            title_options = self.title_options.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "destinationPageId": destination_page_id,
        })
        if copy_attachments is not UNSET:
            field_dict["copyAttachments"] = copy_attachments
        if copy_permissions is not UNSET:
            field_dict["copyPermissions"] = copy_permissions
        if copy_properties is not UNSET:
            field_dict["copyProperties"] = copy_properties
        if copy_labels is not UNSET:
            field_dict["copyLabels"] = copy_labels
        if copy_custom_contents is not UNSET:
            field_dict["copyCustomContents"] = copy_custom_contents
        if copy_descendants is not UNSET:
            field_dict["copyDescendants"] = copy_descendants
        if title_options is not UNSET:
            field_dict["titleOptions"] = title_options

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.copy_page_hierarchy_title_options import CopyPageHierarchyTitleOptions
        d = dict(src_dict)
        destination_page_id = d.pop("destinationPageId")

        copy_attachments = d.pop("copyAttachments", UNSET)

        copy_permissions = d.pop("copyPermissions", UNSET)

        copy_properties = d.pop("copyProperties", UNSET)

        copy_labels = d.pop("copyLabels", UNSET)

        copy_custom_contents = d.pop("copyCustomContents", UNSET)

        copy_descendants = d.pop("copyDescendants", UNSET)

        _title_options = d.pop("titleOptions", UNSET)
        title_options: Union[Unset, CopyPageHierarchyTitleOptions]
        if isinstance(_title_options,  Unset):
            title_options = UNSET
        else:
            title_options = CopyPageHierarchyTitleOptions.from_dict(_title_options)




        copy_page_hierarchy_request = cls(
            destination_page_id=destination_page_id,
            copy_attachments=copy_attachments,
            copy_permissions=copy_permissions,
            copy_properties=copy_properties,
            copy_labels=copy_labels,
            copy_custom_contents=copy_custom_contents,
            copy_descendants=copy_descendants,
            title_options=title_options,
        )


        copy_page_hierarchy_request.additional_properties = d
        return copy_page_hierarchy_request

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
