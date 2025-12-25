from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    title: str = raw_data.title
    status: str = raw_data.status
    location_id: int = raw_data.location_id
    assigned_user_id: int = raw_data.assigned_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "location_id": location_id,
        "created_at_dt": created_at_dt,
        "assigned_user_id": assigned_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    # db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    title: str = raw_data.title
    status: str = raw_data.status
    location_id: int = raw_data.location_id
    assigned_user_id: int = raw_data.assigned_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "location_id": location_id,
            "created_at_dt": created_at_dt,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()

        # db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_inventory_items_id(db: Session, id: int):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    inventory_items_one = query.first()

    inventory_items_one = (
        (
            inventory_items_one.to_dict()
            if hasattr(inventory_items_one, "to_dict")
            else vars(inventory_items_one)
        )
        if inventory_items_one
        else inventory_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_one": inventory_items_one},
    }
    return res


async def post_inventory_items(db: Session, raw_data: schemas.PostInventoryItems):
    sku: str = raw_data.sku
    name: str = raw_data.name
    current_stock: int = raw_data.current_stock
    preferred_supplier_id: int = raw_data.preferred_supplier_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "sku": sku,
        "name": name,
        "created_at_dt": created_at_dt,
        "current_stock": current_stock,
        "preferred_supplier_id": preferred_supplier_id,
    }
    new_inventory_items = models.InventoryItems(**record_to_be_added)
    db.add(new_inventory_items)
    db.commit()
    # db.refresh(new_inventory_items)
    inventory_items_inserted_record = new_inventory_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_inserted_record": inventory_items_inserted_record},
    }
    return res


async def put_inventory_items_id(db: Session, raw_data: schemas.PutInventoryItemsId):
    id: int = raw_data.id
    sku: str = raw_data.sku
    name: str = raw_data.name
    current_stock: int = raw_data.current_stock
    preferred_supplier_id: int = raw_data.preferred_supplier_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))
    inventory_items_edited_record = query.first()

    if inventory_items_edited_record:
        for key, value in {
            "id": id,
            "sku": sku,
            "name": name,
            "created_at_dt": created_at_dt,
            "current_stock": current_stock,
            "preferred_supplier_id": preferred_supplier_id,
        }.items():
            setattr(inventory_items_edited_record, key, value)

        db.commit()

        # db.refresh(inventory_items_edited_record)

        inventory_items_edited_record = (
            inventory_items_edited_record.to_dict()
            if hasattr(inventory_items_edited_record, "to_dict")
            else vars(inventory_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_edited_record": inventory_items_edited_record},
    }
    return res


async def delete_inventory_items_id(db: Session, id: int):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_items_deleted = record_to_delete.to_dict()
    else:
        inventory_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_deleted": inventory_items_deleted},
    }
    return res


async def get_building_locations_id(db: Session, id: int):

    query = db.query(models.BuildingLocations)
    query = query.filter(and_(models.BuildingLocations.id == id))

    building_locations_one = query.first()

    building_locations_one = (
        (
            building_locations_one.to_dict()
            if hasattr(building_locations_one, "to_dict")
            else vars(building_locations_one)
        )
        if building_locations_one
        else building_locations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"building_locations_one": building_locations_one},
    }
    return res


async def post_building_locations(db: Session, raw_data: schemas.PostBuildingLocations):
    name: str = raw_data.name
    address: str = raw_data.address
    area_sq_ft: int = raw_data.area_sq_ft
    manager_user_id: int = raw_data.manager_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "address": address,
        "area_sq_ft": area_sq_ft,
        "created_at_dt": created_at_dt,
        "manager_user_id": manager_user_id,
    }
    new_building_locations = models.BuildingLocations(**record_to_be_added)
    db.add(new_building_locations)
    db.commit()
    # db.refresh(new_building_locations)
    building_locations_inserted_record = new_building_locations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "building_locations_inserted_record": building_locations_inserted_record
        },
    }
    return res


async def put_building_locations_id(
    db: Session, raw_data: schemas.PutBuildingLocationsId
):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    area_sq_ft: int = raw_data.area_sq_ft
    manager_user_id: int = raw_data.manager_user_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.BuildingLocations)
    query = query.filter(and_(models.BuildingLocations.id == id))
    building_locations_edited_record = query.first()

    if building_locations_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "area_sq_ft": area_sq_ft,
            "created_at_dt": created_at_dt,
            "manager_user_id": manager_user_id,
        }.items():
            setattr(building_locations_edited_record, key, value)

        db.commit()

        # db.refresh(building_locations_edited_record)

        building_locations_edited_record = (
            building_locations_edited_record.to_dict()
            if hasattr(building_locations_edited_record, "to_dict")
            else vars(building_locations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"building_locations_edited_record": building_locations_edited_record},
    }
    return res


async def delete_building_locations_id(db: Session, id: int):

    query = db.query(models.BuildingLocations)
    query = query.filter(and_(models.BuildingLocations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        building_locations_deleted = record_to_delete.to_dict()
    else:
        building_locations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"building_locations_deleted": building_locations_deleted},
    }
    return res


async def get_suppliers_id(db: Session, id: int):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    suppliers_one = query.first()

    suppliers_one = (
        (
            suppliers_one.to_dict()
            if hasattr(suppliers_one, "to_dict")
            else vars(suppliers_one)
        )
        if suppliers_one
        else suppliers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_one": suppliers_one},
    }
    return res


async def post_suppliers(db: Session, raw_data: schemas.PostSuppliers):
    name: str = raw_data.name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "phone": phone,
        "created_at_dt": created_at_dt,
        "contact_person": contact_person,
    }
    new_suppliers = models.Suppliers(**record_to_be_added)
    db.add(new_suppliers)
    db.commit()
    # db.refresh(new_suppliers)
    suppliers_inserted_record = new_suppliers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_inserted_record": suppliers_inserted_record},
    }
    return res


async def put_suppliers_id(db: Session, raw_data: schemas.PutSuppliersId):
    id: int = raw_data.id
    name: str = raw_data.name
    contact_person: str = raw_data.contact_person
    phone: str = raw_data.phone
    email: str = raw_data.email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))
    suppliers_edited_record = query.first()

    if suppliers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "phone": phone,
            "created_at_dt": created_at_dt,
            "contact_person": contact_person,
        }.items():
            setattr(suppliers_edited_record, key, value)

        db.commit()

        # db.refresh(suppliers_edited_record)

        suppliers_edited_record = (
            suppliers_edited_record.to_dict()
            if hasattr(suppliers_edited_record, "to_dict")
            else vars(suppliers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_edited_record": suppliers_edited_record},
    }
    return res


async def delete_suppliers_id(db: Session, id: int):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        suppliers_deleted = record_to_delete.to_dict()
    else:
        suppliers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_deleted": suppliers_deleted},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_building_locations(db: Session):

    query = db.query(models.BuildingLocations)

    building_locations_all = query.all()
    building_locations_all = (
        [new_data.to_dict() for new_data in building_locations_all]
        if building_locations_all
        else building_locations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"building_locations_all": building_locations_all},
    }
    return res


async def get_suppliers(db: Session):

    query = db.query(models.Suppliers)

    suppliers_all = query.all()
    suppliers_all = (
        [new_data.to_dict() for new_data in suppliers_all]
        if suppliers_all
        else suppliers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_all": suppliers_all},
    }
    return res


async def get_inventory_items(db: Session):

    query = db.query(models.InventoryItems)

    inventory_items_all = query.all()
    inventory_items_all = (
        [new_data.to_dict() for new_data in inventory_items_all]
        if inventory_items_all
        else inventory_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_all": inventory_items_all},
    }
    return res
