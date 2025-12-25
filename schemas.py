from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BuildingLocations(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    area_sq_ft: Optional[int]=None
    manager_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadBuildingLocations(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    area_sq_ft: Optional[int]=None
    manager_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Suppliers(BaseModel):
    name: Optional[str]=None
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSuppliers(BaseModel):
    name: Optional[str]=None
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class InventoryItems(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    current_stock: Optional[int]=None
    preferred_supplier_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadInventoryItems(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    current_stock: Optional[int]=None
    preferred_supplier_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    title: Optional[str]=None
    status: Optional[str]=None
    location_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    title: Optional[str]=None
    status: Optional[str]=None
    location_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    title: Optional[str]=None
    status: Optional[str]=None
    location_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    status: Optional[str]=None
    location_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventoryItems(BaseModel):
    sku: Optional[str]=None
    name: Optional[str]=None
    current_stock: Optional[int]=None
    preferred_supplier_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryItemsId(BaseModel):
    id: int = Field(...)
    sku: Optional[str]=None
    name: Optional[str]=None
    current_stock: Optional[int]=None
    preferred_supplier_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBuildingLocations(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    area_sq_ft: Optional[int]=None
    manager_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBuildingLocationsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    address: Optional[str]=None
    area_sq_ft: Optional[int]=None
    manager_user_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSuppliers(BaseModel):
    name: Optional[str]=None
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSuppliersId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    contact_person: Optional[str]=None
    phone: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBuildingLocationsIdQueryParams(BaseModel):
    """Query parameter validation for get_building_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBuildingLocationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_building_locations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for get_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for delete_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
