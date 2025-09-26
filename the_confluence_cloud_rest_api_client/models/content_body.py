from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_body_representation import ContentBodyRepresentation
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.web_resource_dependencies import WebResourceDependencies
  from ..models.content_body_expandable import ContentBodyExpandable
  from ..models.embedded_content import EmbeddedContent
  from ..models.content_body_media_token import ContentBodyMediaToken
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="ContentBody")



@_attrs_define
class ContentBody:
    """ 
        Attributes:
            value (str):
            representation (ContentBodyRepresentation):
            embedded_content (Union[Unset, list['EmbeddedContent']]):
            webresource (Union[Unset, WebResourceDependencies]):
            media_token (Union[Unset, ContentBodyMediaToken]):
            field_expandable (Union[Unset, ContentBodyExpandable]):
            field_links (Union[Unset, GenericLinks]):
     """

    value: str
    representation: ContentBodyRepresentation
    embedded_content: Union[Unset, list['EmbeddedContent']] = UNSET
    webresource: Union[Unset, 'WebResourceDependencies'] = UNSET
    media_token: Union[Unset, 'ContentBodyMediaToken'] = UNSET
    field_expandable: Union[Unset, 'ContentBodyExpandable'] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies import WebResourceDependencies
        from ..models.content_body_expandable import ContentBodyExpandable
        from ..models.embedded_content import EmbeddedContent
        from ..models.content_body_media_token import ContentBodyMediaToken
        from ..models.generic_links import GenericLinks
        value = self.value

        representation = self.representation.value

        embedded_content: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.embedded_content, Unset):
            embedded_content = []
            for embedded_content_item_data in self.embedded_content:
                embedded_content_item = embedded_content_item_data.to_dict()
                embedded_content.append(embedded_content_item)



        webresource: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.webresource, Unset):
            webresource = self.webresource.to_dict()

        media_token: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.media_token, Unset):
            media_token = self.media_token.to_dict()

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "representation": representation,
        })
        if embedded_content is not UNSET:
            field_dict["embeddedContent"] = embedded_content
        if webresource is not UNSET:
            field_dict["webresource"] = webresource
        if media_token is not UNSET:
            field_dict["mediaToken"] = media_token
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_resource_dependencies import WebResourceDependencies
        from ..models.content_body_expandable import ContentBodyExpandable
        from ..models.embedded_content import EmbeddedContent
        from ..models.content_body_media_token import ContentBodyMediaToken
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        value = d.pop("value")

        representation = ContentBodyRepresentation(d.pop("representation"))




        embedded_content = []
        _embedded_content = d.pop("embeddedContent", UNSET)
        for embedded_content_item_data in (_embedded_content or []):
            embedded_content_item = EmbeddedContent.from_dict(embedded_content_item_data)



            embedded_content.append(embedded_content_item)


        _webresource = d.pop("webresource", UNSET)
        webresource: Union[Unset, WebResourceDependencies]
        if isinstance(_webresource,  Unset):
            webresource = UNSET
        else:
            webresource = WebResourceDependencies.from_dict(_webresource)




        _media_token = d.pop("mediaToken", UNSET)
        media_token: Union[Unset, ContentBodyMediaToken]
        if isinstance(_media_token,  Unset):
            media_token = UNSET
        else:
            media_token = ContentBodyMediaToken.from_dict(_media_token)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, ContentBodyExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = ContentBodyExpandable.from_dict(_field_expandable)




        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        content_body = cls(
            value=value,
            representation=representation,
            embedded_content=embedded_content,
            webresource=webresource,
            media_token=media_token,
            field_expandable=field_expandable,
            field_links=field_links,
        )


        content_body.additional_properties = d
        return content_body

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
