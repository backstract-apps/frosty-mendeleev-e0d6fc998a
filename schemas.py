from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Attempts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    score: float
    tier: str
    drawn_path_data: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAttempts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    score: float
    tier: str
    drawn_path_data: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leaderboard(BaseModel):
    user_id: int
    best_score: float
    best_tier: str
    updated_at_dt: Optional[Any]=None


class ReadLeaderboard(BaseModel):
    user_id: int
    best_score: float
    best_tier: str
    updated_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAttempts(BaseModel):
    user_id: Optional[int]=None
    score: Any = Field(...)
    tier: str = Field(..., max_length=20)
    drawn_path_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttemptsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    score: Any = Field(...)
    tier: str = Field(..., max_length=20)
    drawn_path_data: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboard(BaseModel):
    user_id: int = Field(...)
    best_score: Any = Field(...)
    best_tier: str = Field(..., max_length=20)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    best_score: Any = Field(...)
    best_tier: str = Field(..., max_length=20)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for get_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttemptsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attempts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
