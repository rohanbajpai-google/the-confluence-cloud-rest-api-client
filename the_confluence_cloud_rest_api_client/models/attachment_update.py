from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.attachment_update_type import AttachmentUpdateType
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.attachment_update_container import AttachmentUpdateContainer
  from ..models.attachment_update_metadata import AttachmentUpdateMetadata
  from ..models.attachment_update_version import AttachmentUpdateVersion





T = TypeVar("T", bound="AttachmentUpdate")



@_attrs_define
class AttachmentUpdate:
    """ 
        Attributes:
            version (AttachmentUpdateVersion): The attachment version. Set this to the current version number of the
                attachment. Note, the version number only needs to be incremented when
                updating the actual attachment, not its properties.
            id (str): The ID of the attachment to be updated.
            type_ (AttachmentUpdateType): Set this to `attachment`.
            title (Union[Unset, str]): The updated name of the attachment.
            metadata (Union[Unset, AttachmentUpdateMetadata]):
            container (Union[Unset, AttachmentUpdateContainer]): The new content to attach the attachment to.
     """

    version: 'AttachmentUpdateVersion'
    id: str
    type_: AttachmentUpdateType
    title: Union[Unset, str] = UNSET
    metadata: Union[Unset, 'AttachmentUpdateMetadata'] = UNSET
    container: Union[Unset, 'AttachmentUpdateContainer'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.attachment_update_container import AttachmentUpdateContainer
        from ..models.attachment_update_metadata import AttachmentUpdateMetadata
        from ..models.attachment_update_version import AttachmentUpdateVersion
        version = self.version.to_dict()

        id = self.id

        type_ = self.type_.value

        title = self.title

        metadata: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        container: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.container, Unset):
            container = self.container.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "id": id,
            "type": type_,
        })
        if title is not UNSET:
            field_dict["title"] = title
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if container is not UNSET:
            field_dict["container"] = container

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attachment_update_container import AttachmentUpdateContainer
        from ..models.attachment_update_metadata import AttachmentUpdateMetadata
        from ..models.attachment_update_version import AttachmentUpdateVersion
        d = dict(src_dict)
        version = AttachmentUpdateVersion.from_dict(d.pop("version"))




        id = d.pop("id")

        type_ = AttachmentUpdateType(d.pop("type"))




        title = d.pop("title", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: Union[Unset, AttachmentUpdateMetadata]
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = AttachmentUpdateMetadata.from_dict(_metadata)




        _container = d.pop("container", UNSET)
        container: Union[Unset, AttachmentUpdateContainer]
        if isinstance(_container,  Unset):
            container = UNSET
        else:
            container = AttachmentUpdateContainer.from_dict(_container)




        attachment_update = cls(
            version=version,
            id=id,
            type_=type_,
            title=title,
            metadata=metadata,
            container=container,
        )


        attachment_update.additional_properties = d
        return attachment_update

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
