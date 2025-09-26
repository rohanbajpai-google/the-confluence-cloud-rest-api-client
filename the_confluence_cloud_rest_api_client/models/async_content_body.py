from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.async_content_body_representation import AsyncContentBodyRepresentation
from ..models.async_content_body_status import AsyncContentBodyStatus
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.web_resource_dependencies import WebResourceDependencies
  from ..models.embedded_content import EmbeddedContent
  from ..models.async_content_body_expandable import AsyncContentBodyExpandable
  from ..models.async_content_body_media_token import AsyncContentBodyMediaToken
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="AsyncContentBody")



@_attrs_define
class AsyncContentBody:
    """ 
        Attributes:
            value (Union[Unset, str]):
            representation (Union[Unset, AsyncContentBodyRepresentation]):
            render_task_id (Union[Unset, str]):
            error (Union[Unset, str]):
            status (Union[Unset, AsyncContentBodyStatus]): Rerunning is reserved for when the job is working, but there is a
                previous run's value in the cache. You may choose to continue polling, or use the cached value.
            embedded_content (Union[Unset, list['EmbeddedContent']]):
            webresource (Union[Unset, WebResourceDependencies]):
            media_token (Union[Unset, AsyncContentBodyMediaToken]):
            field_expandable (Union[Unset, AsyncContentBodyExpandable]):
            field_links (Union[Unset, GenericLinks]):
     """

    value: Union[Unset, str] = UNSET
    representation: Union[Unset, AsyncContentBodyRepresentation] = UNSET
    render_task_id: Union[Unset, str] = UNSET
    error: Union[Unset, str] = UNSET
    status: Union[Unset, AsyncContentBodyStatus] = UNSET
    embedded_content: Union[Unset, list['EmbeddedContent']] = UNSET
    webresource: Union[Unset, 'WebResourceDependencies'] = UNSET
    media_token: Union[Unset, 'AsyncContentBodyMediaToken'] = UNSET
    field_expandable: Union[Unset, 'AsyncContentBodyExpandable'] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies import WebResourceDependencies
        from ..models.embedded_content import EmbeddedContent
        from ..models.async_content_body_expandable import AsyncContentBodyExpandable
        from ..models.async_content_body_media_token import AsyncContentBodyMediaToken
        from ..models.generic_links import GenericLinks
        value = self.value

        representation: Union[Unset, str] = UNSET
        if not isinstance(self.representation, Unset):
            representation = self.representation.value


        render_task_id = self.render_task_id

        error = self.error

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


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
        })
        if value is not UNSET:
            field_dict["value"] = value
        if representation is not UNSET:
            field_dict["representation"] = representation
        if render_task_id is not UNSET:
            field_dict["renderTaskId"] = render_task_id
        if error is not UNSET:
            field_dict["error"] = error
        if status is not UNSET:
            field_dict["status"] = status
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
        from ..models.embedded_content import EmbeddedContent
        from ..models.async_content_body_expandable import AsyncContentBodyExpandable
        from ..models.async_content_body_media_token import AsyncContentBodyMediaToken
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        _representation = d.pop("representation", UNSET)
        representation: Union[Unset, AsyncContentBodyRepresentation]
        if isinstance(_representation,  Unset):
            representation = UNSET
        else:
            representation = AsyncContentBodyRepresentation(_representation)




        render_task_id = d.pop("renderTaskId", UNSET)

        error = d.pop("error", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, AsyncContentBodyStatus]
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = AsyncContentBodyStatus(_status)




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
        media_token: Union[Unset, AsyncContentBodyMediaToken]
        if isinstance(_media_token,  Unset):
            media_token = UNSET
        else:
            media_token = AsyncContentBodyMediaToken.from_dict(_media_token)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, AsyncContentBodyExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = AsyncContentBodyExpandable.from_dict(_field_expandable)




        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        async_content_body = cls(
            value=value,
            representation=representation,
            render_task_id=render_task_id,
            error=error,
            status=status,
            embedded_content=embedded_content,
            webresource=webresource,
            media_token=media_token,
            field_expandable=field_expandable,
            field_links=field_links,
        )


        async_content_body.additional_properties = d
        return async_content_body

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
