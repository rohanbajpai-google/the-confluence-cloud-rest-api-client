from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.copy_page_request_body import CopyPageRequestBody
  from ..models.copy_page_request_destination import CopyPageRequestDestination





T = TypeVar("T", bound="CopyPageRequest")



@_attrs_define
class CopyPageRequest:
    """ 
        Attributes:
            destination (CopyPageRequestDestination): Defines where the page will be copied to, and can be one of the
                following types.

                  - `parent_page`: page will be copied as a child of the specified parent page
                  - `parent_content`: page will be copied as a child of the specified parent content
                  - `space`: page will be copied to the specified space as a root page on the space
                  - `existing_page`: page will be copied and replace the specified page
            copy_attachments (Union[Unset, bool]): If set to `true`, attachments are copied to the destination page.
                Default: False.
            copy_permissions (Union[Unset, bool]): If set to `true`, page permissions are copied to the destination page.
                Default: False.
            copy_properties (Union[Unset, bool]): If set to `true`, content properties are copied to the destination page.
                Default: False.
            copy_labels (Union[Unset, bool]): If set to `true`, labels are copied to the destination page. Default: False.
            copy_custom_contents (Union[Unset, bool]): If set to `true`, custom contents are copied to the destination page.
                Default: False.
            page_title (Union[Unset, str]): If defined, this will replace the title of the destination page.
            body (Union[Unset, CopyPageRequestBody]): If defined, this will replace the body of the destination page.
     """

    destination: 'CopyPageRequestDestination'
    copy_attachments: Union[Unset, bool] = False
    copy_permissions: Union[Unset, bool] = False
    copy_properties: Union[Unset, bool] = False
    copy_labels: Union[Unset, bool] = False
    copy_custom_contents: Union[Unset, bool] = False
    page_title: Union[Unset, str] = UNSET
    body: Union[Unset, 'CopyPageRequestBody'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.copy_page_request_body import CopyPageRequestBody
        from ..models.copy_page_request_destination import CopyPageRequestDestination
        destination = self.destination.to_dict()

        copy_attachments = self.copy_attachments

        copy_permissions = self.copy_permissions

        copy_properties = self.copy_properties

        copy_labels = self.copy_labels

        copy_custom_contents = self.copy_custom_contents

        page_title = self.page_title

        body: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.body, Unset):
            body = self.body.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "destination": destination,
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
        if page_title is not UNSET:
            field_dict["pageTitle"] = page_title
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.copy_page_request_body import CopyPageRequestBody
        from ..models.copy_page_request_destination import CopyPageRequestDestination
        d = dict(src_dict)
        destination = CopyPageRequestDestination.from_dict(d.pop("destination"))




        copy_attachments = d.pop("copyAttachments", UNSET)

        copy_permissions = d.pop("copyPermissions", UNSET)

        copy_properties = d.pop("copyProperties", UNSET)

        copy_labels = d.pop("copyLabels", UNSET)

        copy_custom_contents = d.pop("copyCustomContents", UNSET)

        page_title = d.pop("pageTitle", UNSET)

        _body = d.pop("body", UNSET)
        body: Union[Unset, CopyPageRequestBody]
        if isinstance(_body,  Unset):
            body = UNSET
        else:
            body = CopyPageRequestBody.from_dict(_body)




        copy_page_request = cls(
            destination=destination,
            copy_attachments=copy_attachments,
            copy_permissions=copy_permissions,
            copy_properties=copy_properties,
            copy_labels=copy_labels,
            copy_custom_contents=copy_custom_contents,
            page_title=page_title,
            body=body,
        )


        copy_page_request.additional_properties = d
        return copy_page_request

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
