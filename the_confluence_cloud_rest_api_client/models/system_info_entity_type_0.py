from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="SystemInfoEntityType0")



@_attrs_define
class SystemInfoEntityType0:
    """ 
        Attributes:
            cloud_id (str):
            commit_hash (str):
            base_url (Union[Unset, str]):
            fallback_base_url (Union[Unset, str]):
            edition (Union[Unset, str]):
            site_title (Union[Unset, str]):
            default_locale (Union[Unset, str]):
            default_time_zone (Union[Unset, str]):
            micros_perimeter (Union[Unset, str]):
     """

    cloud_id: str
    commit_hash: str
    base_url: Union[Unset, str] = UNSET
    fallback_base_url: Union[Unset, str] = UNSET
    edition: Union[Unset, str] = UNSET
    site_title: Union[Unset, str] = UNSET
    default_locale: Union[Unset, str] = UNSET
    default_time_zone: Union[Unset, str] = UNSET
    micros_perimeter: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cloud_id = self.cloud_id

        commit_hash = self.commit_hash

        base_url = self.base_url

        fallback_base_url = self.fallback_base_url

        edition = self.edition

        site_title = self.site_title

        default_locale = self.default_locale

        default_time_zone = self.default_time_zone

        micros_perimeter = self.micros_perimeter


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cloudId": cloud_id,
            "commitHash": commit_hash,
        })
        if base_url is not UNSET:
            field_dict["baseUrl"] = base_url
        if fallback_base_url is not UNSET:
            field_dict["fallbackBaseUrl"] = fallback_base_url
        if edition is not UNSET:
            field_dict["edition"] = edition
        if site_title is not UNSET:
            field_dict["siteTitle"] = site_title
        if default_locale is not UNSET:
            field_dict["defaultLocale"] = default_locale
        if default_time_zone is not UNSET:
            field_dict["defaultTimeZone"] = default_time_zone
        if micros_perimeter is not UNSET:
            field_dict["microsPerimeter"] = micros_perimeter

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cloud_id = d.pop("cloudId")

        commit_hash = d.pop("commitHash")

        base_url = d.pop("baseUrl", UNSET)

        fallback_base_url = d.pop("fallbackBaseUrl", UNSET)

        edition = d.pop("edition", UNSET)

        site_title = d.pop("siteTitle", UNSET)

        default_locale = d.pop("defaultLocale", UNSET)

        default_time_zone = d.pop("defaultTimeZone", UNSET)

        micros_perimeter = d.pop("microsPerimeter", UNSET)

        system_info_entity_type_0 = cls(
            cloud_id=cloud_id,
            commit_hash=commit_hash,
            base_url=base_url,
            fallback_base_url=fallback_base_url,
            edition=edition,
            site_title=site_title,
            default_locale=default_locale,
            default_time_zone=default_time_zone,
            micros_perimeter=micros_perimeter,
        )


        system_info_entity_type_0.additional_properties = d
        return system_info_entity_type_0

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
