from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_body_conversion_input_embedded_content_render import ContentBodyConversionInputEmbeddedContentRender
from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_body_create import ContentBodyCreate





T = TypeVar("T", bound="ContentBodyConversionInput")



@_attrs_define
class ContentBodyConversionInput:
    """ 
        Attributes:
            to (str): The name of the target format for the content body conversion.
            body (ContentBodyCreate): This object is used when creating or updating content.
            allow_cache (Union[Unset, bool]): If `false`, the cache will erase its current value and begin a new conversion.
                If `true`, the cache will not erase its current value, and will set the status of the async conversion to
                “RERUNNING”. Once the data is updated, the status will change to “COMPLETED”. Large macros that take a long time
                to convert and that need not be immediately up to date (e.g. a macro in which the new conversion result is the
                same as a previous conversion result that was completed within the last 5 minutes) should set this field to
                `true`. Cache values are stored per user per content body and expansions. Default: False.
            space_key_context (Union[Unset, str]): The space key used for resolving embedded content (page includes, files,
                and links) in the content body. For example, if the source content contains the link `<ac:link><ri:page
                ri:content-title="Example page" /><ac:link>` and the `spaceKeyContext=TEST` parameter is provided, then the link
                will be converted into a link to the "Example page" page in the "TEST" space.
            content_id_context (Union[Unset, str]): The content ID used to find the space for resolving embedded content
                (page includes, files, and links) in the content body. For example, if the source content contains the link
                `<ac:link><ri:page ri:content-title="Example page" /><ac:link>` and the `contentIdContext=123` parameter is
                provided, then the link will be converted into a link to the "Example page" page in the same space that has the
                content with ID=123. Note that `spaceKeyContext` will be ignored if this parameter is provided.
            embedded_content_render (Union[Unset, ContentBodyConversionInputEmbeddedContentRender]): Mode used for rendering
                embedded content, such as attachments. - `current` renders the embedded content using the latest version. -
                `version-at-save` renders the embedded content using the version at the time of save. Default:
                ContentBodyConversionInputEmbeddedContentRender.CURRENT.
            expand (Union[Unset, list[str]]): A multi-value, comma-separated parameter indicating which properties of the
                content to expand and populate. Expands are dependent
                on the `to` conversion format and may be irrelevant for certain conversions (e.g. `macroRenderedOutput` is
                redundant when
                converting to `view` format).

                If rendering to `view` format, and the body content being converted includes arbitrary nested content (such as
                macros); then it is
                necessary to include webresource expands in the request. Webresources for content body are the batched JS and
                CSS dependencies for
                any nested dynamic content (i.e. macros).

                - `embeddedContent` returns metadata for nested content (e.g. page included using page include macro)
                - `mediaToken` returns JWT token for retrieving attachment data from Media API
                - `macroRenderedOutput` additionally converts body to view format
                - `webresource.superbatch.uris.js` returns all common JS dependencies as static URLs
                - `webresource.superbatch.uris.css` returns all common CSS dependencies as static URLs
                - `webresource.superbatch.uris.all` returns all common dependencies as static URLs
                - `webresource.superbatch.tags.all` returns all common JS dependencies as html `<script>` tags
                - `webresource.superbatch.tags.css` returns all common CSS dependencies as html `<style>` tags
                - `webresource.superbatch.tags.js` returns all common dependencies as html `<script>` and `<style>` tags
                - `webresource.uris.js` returns JS dependencies specific to conversion
                - `webresource.uris.css` returns CSS dependencies specific to conversion
                - `webresource.uris.all` returns all dependencies specific to conversion
                - `webresource.tags.all` returns common JS dependencies as html `<script>` tags
                - `webresource.tags.css` returns common CSS dependencies as html `<style>` tags
                - `webresource.tags.js` returns common dependencies as html `<script>` and `<style>` tags
     """

    to: str
    body: 'ContentBodyCreate'
    allow_cache: Union[Unset, bool] = False
    space_key_context: Union[Unset, str] = UNSET
    content_id_context: Union[Unset, str] = UNSET
    embedded_content_render: Union[Unset, ContentBodyConversionInputEmbeddedContentRender] = ContentBodyConversionInputEmbeddedContentRender.CURRENT
    expand: Union[Unset, list[str]] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_body_create import ContentBodyCreate
        to = self.to

        body = self.body.to_dict()

        allow_cache = self.allow_cache

        space_key_context = self.space_key_context

        content_id_context = self.content_id_context

        embedded_content_render: Union[Unset, str] = UNSET
        if not isinstance(self.embedded_content_render, Unset):
            embedded_content_render = self.embedded_content_render.value


        expand: Union[Unset, list[str]] = UNSET
        if not isinstance(self.expand, Unset):
            expand = self.expand




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
            "body": body,
        })
        if allow_cache is not UNSET:
            field_dict["allowCache"] = allow_cache
        if space_key_context is not UNSET:
            field_dict["spaceKeyContext"] = space_key_context
        if content_id_context is not UNSET:
            field_dict["contentIdContext"] = content_id_context
        if embedded_content_render is not UNSET:
            field_dict["embeddedContentRender"] = embedded_content_render
        if expand is not UNSET:
            field_dict["expand"] = expand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_body_create import ContentBodyCreate
        d = dict(src_dict)
        to = d.pop("to")

        body = ContentBodyCreate.from_dict(d.pop("body"))




        allow_cache = d.pop("allowCache", UNSET)

        space_key_context = d.pop("spaceKeyContext", UNSET)

        content_id_context = d.pop("contentIdContext", UNSET)

        _embedded_content_render = d.pop("embeddedContentRender", UNSET)
        embedded_content_render: Union[Unset, ContentBodyConversionInputEmbeddedContentRender]
        if isinstance(_embedded_content_render,  Unset):
            embedded_content_render = UNSET
        else:
            embedded_content_render = ContentBodyConversionInputEmbeddedContentRender(_embedded_content_render)




        expand = cast(list[str], d.pop("expand", UNSET))


        content_body_conversion_input = cls(
            to=to,
            body=body,
            allow_cache=allow_cache,
            space_key_context=space_key_context,
            content_id_context=content_id_context,
            embedded_content_render=embedded_content_render,
            expand=expand,
        )


        content_body_conversion_input.additional_properties = d
        return content_body_conversion_input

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
