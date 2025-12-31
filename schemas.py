from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SourceConnections(BaseModel):
    platform_type: Optional[str]=None
    credential_data: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadSourceConnections(BaseModel):
    platform_type: Optional[str]=None
    credential_data: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdentityRecords(BaseModel):
    platform_id: Optional[str]=None
    platform_type: Optional[str]=None
    last_known_name: Optional[str]=None
    current_image_path: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadIdentityRecords(BaseModel):
    platform_id: Optional[str]=None
    platform_type: Optional[str]=None
    last_known_name: Optional[str]=None
    current_image_path: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProfileQueue(BaseModel):
    submitted_by_user_id: Optional[int]=None
    platform_type: Optional[str]=None
    source_url: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfileQueue(BaseModel):
    submitted_by_user_id: Optional[int]=None
    platform_type: Optional[str]=None
    source_url: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class HarvestAttempts(BaseModel):
    identity_record_id: Optional[int]=None
    user_id: Optional[int]=None
    status: Optional[str]=None
    image_hash: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadHarvestAttempts(BaseModel):
    identity_record_id: Optional[int]=None
    user_id: Optional[int]=None
    status: Optional[str]=None
    image_hash: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostHarvestAttempts(BaseModel):
    identity_record_id: Optional[int]=None
    user_id: Optional[int]=None
    status: Optional[str]=None
    image_hash: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSourceConnections(BaseModel):
    platform_type: Optional[str]=None
    credential_data: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHarvestAttemptsId(BaseModel):
    id: int = Field(...)
    identity_record_id: Optional[int]=None
    user_id: Optional[int]=None
    status: Optional[str]=None
    image_hash: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdentityRecords(BaseModel):
    platform_id: Optional[str]=None
    platform_type: Optional[str]=None
    last_known_name: Optional[str]=None
    current_image_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdentityRecordsId(BaseModel):
    id: int = Field(...)
    platform_id: Optional[str]=None
    platform_type: Optional[str]=None
    last_known_name: Optional[str]=None
    current_image_path: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfileQueue(BaseModel):
    submitted_by_user_id: Optional[int]=None
    platform_type: Optional[str]=None
    source_url: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSourceConnectionsId(BaseModel):
    id: int = Field(...)
    platform_type: Optional[str]=None
    credential_data: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfileQueueId(BaseModel):
    id: int = Field(...)
    submitted_by_user_id: Optional[int]=None
    platform_type: Optional[str]=None
    source_url: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHarvestAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for get_harvest_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSourceConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_source_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdentityRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_identity_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfileQueueIdQueryParams(BaseModel):
    """Query parameter validation for delete_profile_queue_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfileQueueIdQueryParams(BaseModel):
    """Query parameter validation for get_profile_queue_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHarvestAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_harvest_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdentityRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_identity_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSourceConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_source_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
