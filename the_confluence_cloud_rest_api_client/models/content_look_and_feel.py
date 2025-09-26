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
  from ..models.screen_look_and_feel import ScreenLookAndFeel
  from ..models.container_look_and_feel_type_0 import ContainerLookAndFeelType0





T = TypeVar("T", bound="ContentLookAndFeel")



@_attrs_define
class ContentLookAndFeel:
    """ 
        Attributes:
            screen (Union[Unset, ScreenLookAndFeel]):
            container (Union['ContainerLookAndFeelType0', None, Unset]):
            header (Union['ContainerLookAndFeelType0', None, Unset]):
            body (Union['ContainerLookAndFeelType0', None, Unset]):
     """

    screen: Union[Unset, 'ScreenLookAndFeel'] = UNSET
    container: Union['ContainerLookAndFeelType0', None, Unset] = UNSET
    header: Union['ContainerLookAndFeelType0', None, Unset] = UNSET
    body: Union['ContainerLookAndFeelType0', None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.screen_look_and_feel import ScreenLookAndFeel
        from ..models.container_look_and_feel_type_0 import ContainerLookAndFeelType0
        screen: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.screen, Unset):
            screen = self.screen.to_dict()

        container: Union[None, Unset, dict[str, Any]]
        if isinstance(self.container, Unset):
            container = UNSET
        elif isinstance(self.container, ContainerLookAndFeelType0):
            container = self.container.to_dict()
        else:
            container = self.container

        header: Union[None, Unset, dict[str, Any]]
        if isinstance(self.header, Unset):
            header = UNSET
        elif isinstance(self.header, ContainerLookAndFeelType0):
            header = self.header.to_dict()
        else:
            header = self.header

        body: Union[None, Unset, dict[str, Any]]
        if isinstance(self.body, Unset):
            body = UNSET
        elif isinstance(self.body, ContainerLookAndFeelType0):
            body = self.body.to_dict()
        else:
            body = self.body


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if screen is not UNSET:
            field_dict["screen"] = screen
        if container is not UNSET:
            field_dict["container"] = container
        if header is not UNSET:
            field_dict["header"] = header
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.screen_look_and_feel import ScreenLookAndFeel
        from ..models.container_look_and_feel_type_0 import ContainerLookAndFeelType0
        d = dict(src_dict)
        _screen = d.pop("screen", UNSET)
        screen: Union[Unset, ScreenLookAndFeel]
        if isinstance(_screen,  Unset):
            screen = UNSET
        else:
            screen = ScreenLookAndFeel.from_dict(_screen)




        def _parse_container(data: object) -> Union['ContainerLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_container_look_and_feel_type_0 = ContainerLookAndFeelType0.from_dict(data)



                return componentsschemas_container_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContainerLookAndFeelType0', None, Unset], data)

        container = _parse_container(d.pop("container", UNSET))


        def _parse_header(data: object) -> Union['ContainerLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_container_look_and_feel_type_0 = ContainerLookAndFeelType0.from_dict(data)



                return componentsschemas_container_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContainerLookAndFeelType0', None, Unset], data)

        header = _parse_header(d.pop("header", UNSET))


        def _parse_body(data: object) -> Union['ContainerLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_container_look_and_feel_type_0 = ContainerLookAndFeelType0.from_dict(data)



                return componentsschemas_container_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContainerLookAndFeelType0', None, Unset], data)

        body = _parse_body(d.pop("body", UNSET))


        content_look_and_feel = cls(
            screen=screen,
            container=container,
            header=header,
            body=body,
        )


        content_look_and_feel.additional_properties = d
        return content_look_and_feel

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
