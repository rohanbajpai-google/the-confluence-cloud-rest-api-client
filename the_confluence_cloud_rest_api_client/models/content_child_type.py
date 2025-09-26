from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_child_type_attachment import ContentChildTypeAttachment
  from ..models.content_child_type_comment import ContentChildTypeComment
  from ..models.content_child_type_page import ContentChildTypePage
  from ..models.content_child_type_expandable import ContentChildTypeExpandable





T = TypeVar("T", bound="ContentChildType")



@_attrs_define
class ContentChildType:
    """ Shows whether a piece of content has attachments, comments, or child pages/whiteboards.
    Note, this doesn't actually contain the child objects.

        Attributes:
            attachment (Union[Unset, ContentChildTypeAttachment]):
            comment (Union[Unset, ContentChildTypeComment]):
            page (Union[Unset, ContentChildTypePage]):
            field_expandable (Union[Unset, ContentChildTypeExpandable]):
     """

    attachment: Union[Unset, 'ContentChildTypeAttachment'] = UNSET
    comment: Union[Unset, 'ContentChildTypeComment'] = UNSET
    page: Union[Unset, 'ContentChildTypePage'] = UNSET
    field_expandable: Union[Unset, 'ContentChildTypeExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_child_type_attachment import ContentChildTypeAttachment
        from ..models.content_child_type_comment import ContentChildTypeComment
        from ..models.content_child_type_page import ContentChildTypePage
        from ..models.content_child_type_expandable import ContentChildTypeExpandable
        attachment: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        comment: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.comment, Unset):
            comment = self.comment.to_dict()

        page: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.page, Unset):
            page = self.page.to_dict()

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if comment is not UNSET:
            field_dict["comment"] = comment
        if page is not UNSET:
            field_dict["page"] = page
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_child_type_attachment import ContentChildTypeAttachment
        from ..models.content_child_type_comment import ContentChildTypeComment
        from ..models.content_child_type_page import ContentChildTypePage
        from ..models.content_child_type_expandable import ContentChildTypeExpandable
        d = dict(src_dict)
        _attachment = d.pop("attachment", UNSET)
        attachment: Union[Unset, ContentChildTypeAttachment]
        if isinstance(_attachment,  Unset):
            attachment = UNSET
        else:
            attachment = ContentChildTypeAttachment.from_dict(_attachment)




        _comment = d.pop("comment", UNSET)
        comment: Union[Unset, ContentChildTypeComment]
        if isinstance(_comment,  Unset):
            comment = UNSET
        else:
            comment = ContentChildTypeComment.from_dict(_comment)




        _page = d.pop("page", UNSET)
        page: Union[Unset, ContentChildTypePage]
        if isinstance(_page,  Unset):
            page = UNSET
        else:
            page = ContentChildTypePage.from_dict(_page)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, ContentChildTypeExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = ContentChildTypeExpandable.from_dict(_field_expandable)




        content_child_type = cls(
            attachment=attachment,
            comment=comment,
            page=page,
            field_expandable=field_expandable,
        )


        content_child_type.additional_properties = d
        return content_child_type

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
