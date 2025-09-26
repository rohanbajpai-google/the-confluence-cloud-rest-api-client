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
  from ..models.navigation_look_and_feel_type_0 import NavigationLookAndFeelType0
  from ..models.top_navigation_look_and_feel import TopNavigationLookAndFeel
  from ..models.button_look_and_feel_type_0 import ButtonLookAndFeelType0
  from ..models.search_field_look_and_feel_type_0 import SearchFieldLookAndFeelType0





T = TypeVar("T", bound="HorizontalHeaderLookAndFeel")



@_attrs_define
class HorizontalHeaderLookAndFeel:
    """ 
        Attributes:
            background_color (str):
            primary_navigation (TopNavigationLookAndFeel):
            button (Union['ButtonLookAndFeelType0', None, Unset]):
            secondary_navigation (Union['NavigationLookAndFeelType0', None, Unset]):
            search (Union['SearchFieldLookAndFeelType0', None, Unset]):
     """

    background_color: str
    primary_navigation: 'TopNavigationLookAndFeel'
    button: Union['ButtonLookAndFeelType0', None, Unset] = UNSET
    secondary_navigation: Union['NavigationLookAndFeelType0', None, Unset] = UNSET
    search: Union['SearchFieldLookAndFeelType0', None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.navigation_look_and_feel_type_0 import NavigationLookAndFeelType0
        from ..models.top_navigation_look_and_feel import TopNavigationLookAndFeel
        from ..models.button_look_and_feel_type_0 import ButtonLookAndFeelType0
        from ..models.search_field_look_and_feel_type_0 import SearchFieldLookAndFeelType0
        background_color = self.background_color

        primary_navigation = self.primary_navigation.to_dict()

        button: Union[None, Unset, dict[str, Any]]
        if isinstance(self.button, Unset):
            button = UNSET
        elif isinstance(self.button, ButtonLookAndFeelType0):
            button = self.button.to_dict()
        else:
            button = self.button

        secondary_navigation: Union[None, Unset, dict[str, Any]]
        if isinstance(self.secondary_navigation, Unset):
            secondary_navigation = UNSET
        elif isinstance(self.secondary_navigation, NavigationLookAndFeelType0):
            secondary_navigation = self.secondary_navigation.to_dict()
        else:
            secondary_navigation = self.secondary_navigation

        search: Union[None, Unset, dict[str, Any]]
        if isinstance(self.search, Unset):
            search = UNSET
        elif isinstance(self.search, SearchFieldLookAndFeelType0):
            search = self.search.to_dict()
        else:
            search = self.search


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "backgroundColor": background_color,
            "primaryNavigation": primary_navigation,
        })
        if button is not UNSET:
            field_dict["button"] = button
        if secondary_navigation is not UNSET:
            field_dict["secondaryNavigation"] = secondary_navigation
        if search is not UNSET:
            field_dict["search"] = search

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.navigation_look_and_feel_type_0 import NavigationLookAndFeelType0
        from ..models.top_navigation_look_and_feel import TopNavigationLookAndFeel
        from ..models.button_look_and_feel_type_0 import ButtonLookAndFeelType0
        from ..models.search_field_look_and_feel_type_0 import SearchFieldLookAndFeelType0
        d = dict(src_dict)
        background_color = d.pop("backgroundColor")

        primary_navigation = TopNavigationLookAndFeel.from_dict(d.pop("primaryNavigation"))




        def _parse_button(data: object) -> Union['ButtonLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_button_look_and_feel_type_0 = ButtonLookAndFeelType0.from_dict(data)



                return componentsschemas_button_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['ButtonLookAndFeelType0', None, Unset], data)

        button = _parse_button(d.pop("button", UNSET))


        def _parse_secondary_navigation(data: object) -> Union['NavigationLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_navigation_look_and_feel_type_0 = NavigationLookAndFeelType0.from_dict(data)



                return componentsschemas_navigation_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['NavigationLookAndFeelType0', None, Unset], data)

        secondary_navigation = _parse_secondary_navigation(d.pop("secondaryNavigation", UNSET))


        def _parse_search(data: object) -> Union['SearchFieldLookAndFeelType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_search_field_look_and_feel_type_0 = SearchFieldLookAndFeelType0.from_dict(data)



                return componentsschemas_search_field_look_and_feel_type_0
            except: # noqa: E722
                pass
            return cast(Union['SearchFieldLookAndFeelType0', None, Unset], data)

        search = _parse_search(d.pop("search", UNSET))


        horizontal_header_look_and_feel = cls(
            background_color=background_color,
            primary_navigation=primary_navigation,
            button=button,
            secondary_navigation=secondary_navigation,
            search=search,
        )


        horizontal_header_look_and_feel.additional_properties = d
        return horizontal_header_look_and_feel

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
