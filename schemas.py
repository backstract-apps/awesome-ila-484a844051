from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Templates(BaseModel):
    name: str
    preview_url: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTemplates(BaseModel):
    name: str
    preview_url: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserBillings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_tier: Optional[str]=None
    trial_start_dt: Optional[Any]=None
    trial_end_dt: Optional[Any]=None
    is_billing_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserBillings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_tier: Optional[str]=None
    trial_start_dt: Optional[Any]=None
    trial_end_dt: Optional[Any]=None
    is_billing_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    platform_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    platform_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VideoGenerations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    template_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    result_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadVideoGenerations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    template_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    result_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    platform_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[int]=None
    platform_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTemplates(BaseModel):
    name: str = Field(..., max_length=100)
    preview_url: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTemplatesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    preview_url: Optional[str]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVideoGenerations(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    status: Optional[str]=None
    result_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVideoGenerationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    status: Optional[str]=None
    result_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserBillings(BaseModel):
    user_id: Optional[int]=None
    plan_tier: Optional[str]=None
    trial_start_dt: Optional[str]=None
    trial_end_dt: Optional[str]=None
    is_billing_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserBillingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    plan_tier: Optional[str]=None
    trial_start_dt: Optional[str]=None
    trial_end_dt: Optional[str]=None
    is_billing_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserBillingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_billings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVideoGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for get_video_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVideoGenerationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_video_generations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserBillingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_billings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
