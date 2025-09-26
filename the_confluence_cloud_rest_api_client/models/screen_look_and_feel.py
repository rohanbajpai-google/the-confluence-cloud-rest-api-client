from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.screen_look_and_feel_layer_type_0 import ScreenLookAndFeelLayerType0





T = TypeVar("T", bound="ScreenLookAndFeel")



@_attrs_define
class ScreenLookAndFeel:
    """ 
        Attributes:
            background (str):
            background_attachment (Union[None, Unset, str]):
            background_blend_mode (Union[None, Unset, str]):
            background_clip (Union[None, Unset, str]):
            background_color (Union[None, Unset, str]):
            background_image (Union[None, Unset, str]):
            background_origin (Union[None, Unset, str]):
            background_position (Union[None, Unset, str]):
            background_repeat (Union[None, Unset, str]):
            background_size (Union[None, Unset, str]):
            layer (Union['ScreenLookAndFeelLayerType0', None, Unset]):
            gutter_top (Union[None, Unset, str]):
            gutter_right (Union[None, Unset, str]):
            gutter_bottom (Union[None, Unset, str]):
            gutter_left (Union[None, Unset, str]):
     """

    background: str
    background_attachment: Union[None, Unset, str] = UNSET
    background_blend_mode: Union[None, Unset, str] = UNSET
    background_clip: Union[None, Unset, str] = UNSET
    background_color: Union[None, Unset, str] = UNSET
    background_image: Union[None, Unset, str] = UNSET
    background_origin: Union[None, Unset, str] = UNSET
    background_position: Union[None, Unset, str] = UNSET
    background_repeat: Union[None, Unset, str] = UNSET
    background_size: Union[None, Unset, str] = UNSET
    layer: Union['ScreenLookAndFeelLayerType0', None, Unset] = UNSET
    gutter_top: Union[None, Unset, str] = UNSET
    gutter_right: Union[None, Unset, str] = UNSET
    gutter_bottom: Union[None, Unset, str] = UNSET
    gutter_left: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.screen_look_and_feel_layer_type_0 import ScreenLookAndFeelLayerType0
        background = self.background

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

        background_color: Union[None, Unset, str]
        if isinstance(self.background_color, Unset):
            background_color = UNSET
        else:
            background_color = self.background_color

        background_image: Union[None, Unset, str]
        if isinstance(self.background_image, Unset):
            background_image = UNSET
        else:
            background_image = self.background_image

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

        background_size: Union[None, Unset, str]
        if isinstance(self.background_size, Unset):
            background_size = UNSET
        else:
            background_size = self.background_size

        layer: Union[None, Unset, dict[str, Any]]
        if isinstance(self.layer, Unset):
            layer = UNSET
        elif isinstance(self.layer, ScreenLookAndFeelLayerType0):
            layer = self.layer.to_dict()
        else:
            layer = self.layer

        gutter_top: Union[None, Unset, str]
        if isinstance(self.gutter_top, Unset):
            gutter_top = UNSET
        else:
            gutter_top = self.gutter_top

        gutter_right: Union[None, Unset, str]
        if isinstance(self.gutter_right, Unset):
            gutter_right = UNSET
        else:
            gutter_right = self.gutter_right

        gutter_bottom: Union[None, Unset, str]
        if isinstance(self.gutter_bottom, Unset):
            gutter_bottom = UNSET
        else:
            gutter_bottom = self.gutter_bottom

        gutter_left: Union[None, Unset, str]
        if isinstance(self.gutter_left, Unset):
            gutter_left = UNSET
        else:
            gutter_left = self.gutter_left


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "background": background,
        })
        if background_attachment is not UNSET:
            field_dict["backgroundAttachment"] = background_attachment
        if background_blend_mode is not UNSET:
            field_dict["backgroundBlendMode"] = background_blend_mode
        if background_clip is not UNSET:
            field_dict["backgroundClip"] = background_clip
        if background_color is not UNSET:
            field_dict["backgroundColor"] = background_color
        if background_image is not UNSET:
            field_dict["backgroundImage"] = background_image
        if background_origin is not UNSET:
            field_dict["backgroundOrigin"] = background_origin
        if background_position is not UNSET:
            field_dict["backgroundPosition"] = background_position
        if background_repeat is not UNSET:
            field_dict["backgroundRepeat"] = background_repeat
        if background_size is not UNSET:
            field_dict["backgroundSize"] = background_size
        if layer is not UNSET:
            field_dict["layer"] = layer
        if gutter_top is not UNSET:
            field_dict["gutterTop"] = gutter_top
        if gutter_right is not UNSET:
            field_dict["gutterRight"] = gutter_right
        if gutter_bottom is not UNSET:
            field_dict["gutterBottom"] = gutter_bottom
        if gutter_left is not UNSET:
            field_dict["gutterLeft"] = gutter_left

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen_look_and_feel_layer_type_0 import ScreenLookAndFeelLayerType0
        d = dict(src_dict)
        background = d.pop("background")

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


        def _parse_background_color(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_color = _parse_background_color(d.pop("backgroundColor", UNSET))


        def _parse_background_image(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_image = _parse_background_image(d.pop("backgroundImage", UNSET))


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


        def _parse_background_size(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        background_size = _parse_background_size(d.pop("backgroundSize", UNSET))


        def _parse_layer(data: object) -> Union['ScreenLookAndFeelLayerType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                layer_type_0 = ScreenLookAndFeelLayerType0.from_dict(data)



                return layer_type_0
            except: # noqa: E722
                pass
            return cast(Union['ScreenLookAndFeelLayerType0', None, Unset], data)

        layer = _parse_layer(d.pop("layer", UNSET))


        def _parse_gutter_top(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        gutter_top = _parse_gutter_top(d.pop("gutterTop", UNSET))


        def _parse_gutter_right(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        gutter_right = _parse_gutter_right(d.pop("gutterRight", UNSET))


        def _parse_gutter_bottom(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        gutter_bottom = _parse_gutter_bottom(d.pop("gutterBottom", UNSET))


        def _parse_gutter_left(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        gutter_left = _parse_gutter_left(d.pop("gutterLeft", UNSET))


        screen_look_and_feel = cls(
            background=background,
            background_attachment=background_attachment,
            background_blend_mode=background_blend_mode,
            background_clip=background_clip,
            background_color=background_color,
            background_image=background_image,
            background_origin=background_origin,
            background_position=background_position,
            background_repeat=background_repeat,
            background_size=background_size,
            layer=layer,
            gutter_top=gutter_top,
            gutter_right=gutter_right,
            gutter_bottom=gutter_bottom,
            gutter_left=gutter_left,
        )


        screen_look_and_feel.additional_properties = d
        return screen_look_and_feel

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
