from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="ContainerLookAndFeelType0")



@_attrs_define
class ContainerLookAndFeelType0:
    """ 
        Attributes:
            background (str):
            background_color (Union[None, str]):
            background_image (Union[None, str]):
            background_size (Union[None, str]):
            padding (str):
            border_radius (str):
            background_attachment (Union[None, Unset, str]):
            background_blend_mode (Union[None, Unset, str]):
            background_clip (Union[None, Unset, str]):
            background_origin (Union[None, Unset, str]):
            background_position (Union[None, Unset, str]):
            background_repeat (Union[None, Unset, str]):
     """

    background: str
    background_color: Union[None, str]
    background_image: Union[None, str]
    background_size: Union[None, str]
    padding: str
    border_radius: str
    background_attachment: Union[None, Unset, str] = UNSET
    background_blend_mode: Union[None, Unset, str] = UNSET
    background_clip: Union[None, Unset, str] = UNSET
    background_origin: Union[None, Unset, str] = UNSET
    background_position: Union[None, Unset, str] = UNSET
    background_repeat: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        background = self.background

        background_color: Union[None, str]
        background_color = self.background_color

        background_image: Union[None, str]
        background_image = self.background_image

        background_size: Union[None, str]
        background_size = self.background_size

        padding = self.padding

        border_radius = self.border_radius

        background_attachment: Union[None, Unset, str]
        if isinstance(self.background_attachment, Unset):
            background_attachment = UNSET
        else:
            background_attachment = self.background_attachment

        background_blend_mode: Union[None, Unset, str]
        if isinstance(self.background_blend_mode, Unset):
            background_blend_mode = UNSET
        else:
            background_blend_mode = self.background_blend_mode

        background_clip: Union[None, Unset, str]
        if isinstance(self.background_clip, Unset):
            background_clip = UNSET
        else:
            background_clip = self.background_clip

        background_origin: Union[None, Unset, str]
        if isinstance(self.background_origin, Unset):
            background_origin = UNSET
        else:
            background_origin = self.background_origin

        background_position: Union[None, Unset, str]
        if isinstance(self.background_position, Unset):
            background_position = UNSET
        else:
            background_position = self.background_position

        background_repeat: Union[None, Unset, str]
        if isinstance(self.background_repeat, Unset):
            background_repeat = UNSET
        else:
            background_repeat = self.background_repeat


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "background": background,
            "backgroundColor": background_color,
            "backgroundImage": background_image,
            "backgroundSize": background_size,
            "padding": padding,
            "borderRadius": border_radius,
        })
        if background_attachment is not UNSET:
            field_dict["backgroundAttachment"] = background_attachment
        if background_blend_mode is not UNSET:
            field_dict["backgroundBlendMode"] = background_blend_mode
        if background_clip is not UNSET:
            field_dict["backgroundClip"] = background_clip
        if background_origin is not UNSET:
            field_dict["backgroundOrigin"] = background_origin
        if background_position is not UNSET:
            field_dict["backgroundPosition"] = background_position
        if background_repeat is not UNSET:
            field_dict["backgroundRepeat"] = background_repeat

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        background = d.pop("background")

        def _parse_background_color(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        background_color = _parse_background_color(d.pop("backgroundColor"))


        def _parse_background_image(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        background_image = _parse_background_image(d.pop("backgroundImage"))


        def _parse_background_size(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        background_size = _parse_background_size(d.pop("backgroundSize"))


        padding = d.pop("padding")

        border_radius = d.pop("borderRadius")

        def _parse_background_attachment(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_attachment = _parse_background_attachment(d.pop("backgroundAttachment", UNSET))


        def _parse_background_blend_mode(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_blend_mode = _parse_background_blend_mode(d.pop("backgroundBlendMode", UNSET))


        def _parse_background_clip(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_clip = _parse_background_clip(d.pop("backgroundClip", UNSET))


        def _parse_background_origin(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_origin = _parse_background_origin(d.pop("backgroundOrigin", UNSET))


        def _parse_background_position(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_position = _parse_background_position(d.pop("backgroundPosition", UNSET))


        def _parse_background_repeat(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_repeat = _parse_background_repeat(d.pop("backgroundRepeat", UNSET))


        container_look_and_feel_type_0 = cls(
            background=background,
            background_color=background_color,
            background_image=background_image,
            background_size=background_size,
            padding=padding,
            border_radius=border_radius,
            background_attachment=background_attachment,
            background_blend_mode=background_blend_mode,
            background_clip=background_clip,
            background_origin=background_origin,
            background_position=background_position,
            background_repeat=background_repeat,
        )


        container_look_and_feel_type_0.additional_properties = d
        return container_look_and_feel_type_0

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
