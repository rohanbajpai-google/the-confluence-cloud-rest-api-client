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
  from ..models.look_and_feel_headings import LookAndFeelHeadings
  from ..models.content_look_and_feel import ContentLookAndFeel
  from ..models.look_and_feel_links import LookAndFeelLinks
  from ..models.header_look_and_feel import HeaderLookAndFeel
  from ..models.look_and_feel_borders_and_dividers import LookAndFeelBordersAndDividers
  from ..models.generic_links import GenericLinks
  from ..models.look_and_feel_space_reference_type_0 import LookAndFeelSpaceReferenceType0
  from ..models.menus_look_and_feel import MenusLookAndFeel
  from ..models.horizontal_header_look_and_feel import HorizontalHeaderLookAndFeel





T = TypeVar("T", bound="LookAndFeelWithLinks")



@_attrs_define
class LookAndFeelWithLinks:
    """ Look and feel settings returned after an update.

        Attributes:
            headings (LookAndFeelHeadings):
            links (LookAndFeelLinks):
            menus (MenusLookAndFeel):
            header (HeaderLookAndFeel):
            content (ContentLookAndFeel):
            borders_and_dividers (LookAndFeelBordersAndDividers):
            horizontal_header (Union[Unset, HorizontalHeaderLookAndFeel]):
            space_reference (Union['LookAndFeelSpaceReferenceType0', None, Unset]):
            field_links (Union[Unset, GenericLinks]):
     """

    headings: 'LookAndFeelHeadings'
    links: 'LookAndFeelLinks'
    menus: 'MenusLookAndFeel'
    header: 'HeaderLookAndFeel'
    content: 'ContentLookAndFeel'
    borders_and_dividers: 'LookAndFeelBordersAndDividers'
    horizontal_header: Union[Unset, 'HorizontalHeaderLookAndFeel'] = UNSET
    space_reference: Union['LookAndFeelSpaceReferenceType0', None, Unset] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.look_and_feel_headings import LookAndFeelHeadings
        from ..models.content_look_and_feel import ContentLookAndFeel
        from ..models.look_and_feel_links import LookAndFeelLinks
        from ..models.header_look_and_feel import HeaderLookAndFeel
        from ..models.look_and_feel_borders_and_dividers import LookAndFeelBordersAndDividers
        from ..models.generic_links import GenericLinks
        from ..models.look_and_feel_space_reference_type_0 import LookAndFeelSpaceReferenceType0
        from ..models.menus_look_and_feel import MenusLookAndFeel
        from ..models.horizontal_header_look_and_feel import HorizontalHeaderLookAndFeel
        headings = self.headings.to_dict()

        links = self.links.to_dict()

        menus = self.menus.to_dict()

        header = self.header.to_dict()

        content = self.content.to_dict()

        borders_and_dividers = self.borders_and_dividers.to_dict()

        horizontal_header: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.horizontal_header, Unset):
            horizontal_header = self.horizontal_header.to_dict()

        space_reference: Union[None, Unset, dict[str, Any]]
        if isinstance(self.space_reference, Unset):
            space_reference = UNSET
        elif isinstance(self.space_reference, LookAndFeelSpaceReferenceType0):
            space_reference = self.space_reference.to_dict()
        else:
            space_reference = self.space_reference

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "headings": headings,
            "links": links,
            "menus": menus,
            "header": header,
            "content": content,
            "bordersAndDividers": borders_and_dividers,
        })
        if horizontal_header is not UNSET:
            field_dict["horizontalHeader"] = horizontal_header
        if space_reference is not UNSET:
            field_dict["spaceReference"] = space_reference
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.look_and_feel_headings import LookAndFeelHeadings
        from ..models.content_look_and_feel import ContentLookAndFeel
        from ..models.look_and_feel_links import LookAndFeelLinks
        from ..models.header_look_and_feel import HeaderLookAndFeel
        from ..models.look_and_feel_borders_and_dividers import LookAndFeelBordersAndDividers
        from ..models.generic_links import GenericLinks
        from ..models.look_and_feel_space_reference_type_0 import LookAndFeelSpaceReferenceType0
        from ..models.menus_look_and_feel import MenusLookAndFeel
        from ..models.horizontal_header_look_and_feel import HorizontalHeaderLookAndFeel
        d = dict(src_dict)
        headings = LookAndFeelHeadings.from_dict(d.pop("headings"))




        links = LookAndFeelLinks.from_dict(d.pop("links"))




        menus = MenusLookAndFeel.from_dict(d.pop("menus"))




        header = HeaderLookAndFeel.from_dict(d.pop("header"))




        content = ContentLookAndFeel.from_dict(d.pop("content"))




        borders_and_dividers = LookAndFeelBordersAndDividers.from_dict(d.pop("bordersAndDividers"))




        _horizontal_header = d.pop("horizontalHeader", UNSET)
        horizontal_header: Union[Unset, HorizontalHeaderLookAndFeel]
        if isinstance(_horizontal_header,  Unset):
            horizontal_header = UNSET
        else:
            horizontal_header = HorizontalHeaderLookAndFeel.from_dict(_horizontal_header)




        def _parse_space_reference(data: object) -> Union['LookAndFeelSpaceReferenceType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                space_reference_type_0 = LookAndFeelSpaceReferenceType0.from_dict(data)



                return space_reference_type_0
            except: # noqa: E722
                pass
            return cast(Union['LookAndFeelSpaceReferenceType0', None, Unset], data)

        space_reference = _parse_space_reference(d.pop("spaceReference", UNSET))


        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        look_and_feel_with_links = cls(
            headings=headings,
            links=links,
            menus=menus,
            header=header,
            content=content,
            borders_and_dividers=borders_and_dividers,
            horizontal_header=horizontal_header,
            space_reference=space_reference,
            field_links=field_links,
        )


        look_and_feel_with_links.additional_properties = d
        return look_and_feel_with_links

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
