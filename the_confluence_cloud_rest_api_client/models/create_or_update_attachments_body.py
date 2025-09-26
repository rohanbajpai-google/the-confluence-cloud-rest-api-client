from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import Union






T = TypeVar("T", bound="CreateOrUpdateAttachmentsBody")



@_attrs_define
class CreateOrUpdateAttachmentsBody:
    """ 
        Attributes:
            file (File): The relative location and name of the attachment to be added to
                the content.
            minor_edit (File): If `minorEdits` is set to 'true', no notification email or activity stream
                will be generated when the attachment is added to the content.
            comment (Union[Unset, File]): The comment for the attachment that is being added.
                If you specify a comment, then every file must have a comment and
                the comments must be in the same order as the files. Alternatively,
                don't specify any comments.
     """

    file: File
    minor_edit: File
    comment: Union[Unset, File] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()


        minor_edit = self.minor_edit.to_tuple()


        comment: Union[Unset, FileTypes] = UNSET
        if not isinstance(self.comment, Unset):
            comment = self.comment.to_tuple()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "file": file,
            "minorEdit": minor_edit,
        })
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))



        files.append(("minorEdit", self.minor_edit.to_tuple()))



        if not isinstance(self.comment, Unset):
            files.append(("comment", self.comment.to_tuple()))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(
             payload = BytesIO(d.pop("file"))
        )




        minor_edit = File(
             payload = BytesIO(d.pop("minorEdit"))
        )




        _comment = d.pop("comment", UNSET)
        comment: Union[Unset, File]
        if isinstance(_comment,  Unset):
            comment = UNSET
        else:
            comment = File(
             payload = BytesIO(_comment)
        )




        create_or_update_attachments_body = cls(
            file=file,
            minor_edit=minor_edit,
            comment=comment,
        )


        create_or_update_attachments_body.additional_properties = d
        return create_or_update_attachments_body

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
