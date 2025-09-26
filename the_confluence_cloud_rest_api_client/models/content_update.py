from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_update_status import ContentUpdateStatus
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.content_update_version_type_0 import ContentUpdateVersionType0
  from ..models.content_update_ancestors_type_0_item import ContentUpdateAncestorsType0Item
  from ..models.content_update_body import ContentUpdateBody





T = TypeVar("T", bound="ContentUpdate")



@_attrs_define
class ContentUpdate:
    """ 
        Attributes:
            version (Union['ContentUpdateVersionType0', None]): The new version for the updated content. Set this to the
                current version number incremented by one, unless you are changing the status to 'draft' which must have a
                version number of 1.

                To get the current version number, use [Get content by ID](#api-content-id-get) and retrieve `version.number`.
            type_ (Union[None, str]): The type of content. Set this to the current type of the content. For example, - page
                - blogpost - comment - attachment
            title (Union[None, Unset, str]): The updated title of the content. If you are updating a non-draft `page` or
                `blogpost`, title is required. If you are not changing the title, set this field to the the current title.
            status (Union[Unset, ContentUpdateStatus]): The updated status of the content. Note, if you change the status of
                a page from
                'current' to 'draft' and it has an existing draft, the existing draft will be deleted
                in favor of the updated page.
            ancestors (Union[None, Unset, list['ContentUpdateAncestorsType0Item']]): The new parent for the content. Only
                one parent content 'id' can be specified.
            body (Union[Unset, ContentUpdateBody]): The updated body of the content. Does not apply to attachments.
                If you are not sure how to generate these formats, you can create a page in the
                Confluence application, retrieve the content using [Get content](#api-content-get),
                and expand the desired content format, e.g. `expand=body.storage`.
     """

    version: Union['ContentUpdateVersionType0', None]
    type_: Union[None, str]
    title: Union[None, Unset, str] = UNSET
    status: Union[Unset, ContentUpdateStatus] = UNSET
    ancestors: Union[None, Unset, list['ContentUpdateAncestorsType0Item']] = UNSET
    body: Union[Unset, 'ContentUpdateBody'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_update_version_type_0 import ContentUpdateVersionType0
        from ..models.content_update_ancestors_type_0_item import ContentUpdateAncestorsType0Item
        from ..models.content_update_body import ContentUpdateBody
        version: Union[None, dict[str, Any]]
        if isinstance(self.version, ContentUpdateVersionType0):
            version = self.version.to_dict()
        else:
            version = self.version

        type_: Union[None, str]
        type_ = self.type_

        title: Union[None, Unset, str]
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        ancestors: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.ancestors, Unset):
            ancestors = UNSET
        elif isinstance(self.ancestors, list):
            ancestors = []
            for ancestors_type_0_item_data in self.ancestors:
                ancestors_type_0_item = ancestors_type_0_item_data.to_dict()
                ancestors.append(ancestors_type_0_item)


        else:
            ancestors = self.ancestors

        body: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.body, Unset):
            body = self.body.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "type": type_,
        })
        if title is not UNSET:
            field_dict["title"] = title
        if status is not UNSET:
            field_dict["status"] = status
        if ancestors is not UNSET:
            field_dict["ancestors"] = ancestors
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_update_version_type_0 import ContentUpdateVersionType0
        from ..models.content_update_ancestors_type_0_item import ContentUpdateAncestorsType0Item
        from ..models.content_update_body import ContentUpdateBody
        d = dict(src_dict)
        def _parse_version(data: object) -> Union['ContentUpdateVersionType0', None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                version_type_0 = ContentUpdateVersionType0.from_dict(data)



                return version_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContentUpdateVersionType0', None], data)

        version = _parse_version(d.pop("version"))


        def _parse_type_(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        type_ = _parse_type_(d.pop("type"))


        def _parse_title(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        title = _parse_title(d.pop("title", UNSET))


        _status = d.pop("status", UNSET)
        status: Union[Unset, ContentUpdateStatus]
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = ContentUpdateStatus(_status)




        def _parse_ancestors(data: object) -> Union[None, Unset, list['ContentUpdateAncestorsType0Item']]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ancestors_type_0 = []
                _ancestors_type_0 = data
                for ancestors_type_0_item_data in (_ancestors_type_0):
                    ancestors_type_0_item = ContentUpdateAncestorsType0Item.from_dict(ancestors_type_0_item_data)



                    ancestors_type_0.append(ancestors_type_0_item)

                return ancestors_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, list['ContentUpdateAncestorsType0Item']], data)

        ancestors = _parse_ancestors(d.pop("ancestors", UNSET))


        _body = d.pop("body", UNSET)
        body: Union[Unset, ContentUpdateBody]
        if isinstance(_body,  Unset):
            body = UNSET
        else:
            body = ContentUpdateBody.from_dict(_body)




        content_update = cls(
            version=version,
            type_=type_,
            title=title,
            status=status,
            ancestors=ancestors,
            body=body,
        )


        content_update.additional_properties = d
        return content_update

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
