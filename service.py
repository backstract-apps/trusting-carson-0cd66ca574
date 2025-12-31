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


async def get_identity_records(db: Session):

    query = db.query(models.IdentityRecords)

    identity_records_all = query.all()
    identity_records_all = (
        [new_data.to_dict() for new_data in identity_records_all]
        if identity_records_all
        else identity_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"identity_records_all": identity_records_all},
    }
    return res


async def get_source_connections(db: Session):

    query = db.query(models.SourceConnections)

    source_connections_all = query.all()
    source_connections_all = (
        [new_data.to_dict() for new_data in source_connections_all]
        if source_connections_all
        else source_connections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"source_connections_all": source_connections_all},
    }
    return res


async def get_harvest_attempts(db: Session):

    query = db.query(models.HarvestAttempts)

    harvest_attempts_all = query.all()
    harvest_attempts_all = (
        [new_data.to_dict() for new_data in harvest_attempts_all]
        if harvest_attempts_all
        else harvest_attempts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"harvest_attempts_all": harvest_attempts_all},
    }
    return res


async def get_profile_queue(db: Session):

    query = db.query(models.ProfileQueue)

    profile_queue_all = query.all()
    profile_queue_all = (
        [new_data.to_dict() for new_data in profile_queue_all]
        if profile_queue_all
        else profile_queue_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_queue_all": profile_queue_all},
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


async def get_harvest_attempts_id(db: Session, id: int):

    query = db.query(models.HarvestAttempts)
    query = query.filter(and_(models.HarvestAttempts.id == id))

    harvest_attempts_one = query.first()

    harvest_attempts_one = (
        (
            harvest_attempts_one.to_dict()
            if hasattr(harvest_attempts_one, "to_dict")
            else vars(harvest_attempts_one)
        )
        if harvest_attempts_one
        else harvest_attempts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"harvest_attempts_one": harvest_attempts_one},
    }
    return res


async def get_source_connections_id(db: Session, id: int):

    query = db.query(models.SourceConnections)
    query = query.filter(and_(models.SourceConnections.id == id))

    source_connections_one = query.first()

    source_connections_one = (
        (
            source_connections_one.to_dict()
            if hasattr(source_connections_one, "to_dict")
            else vars(source_connections_one)
        )
        if source_connections_one
        else source_connections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"source_connections_one": source_connections_one},
    }
    return res


async def post_harvest_attempts(db: Session, raw_data: schemas.PostHarvestAttempts):
    identity_record_id: int = raw_data.identity_record_id
    user_id: int = raw_data.user_id
    status: str = raw_data.status
    image_hash: str = raw_data.image_hash
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "image_hash": image_hash,
        "created_at_dt": created_at_dt,
        "identity_record_id": identity_record_id,
    }
    new_harvest_attempts = models.HarvestAttempts(**record_to_be_added)
    db.add(new_harvest_attempts)
    db.commit()
    # db.refresh(new_harvest_attempts)
    harvest_attempts_inserted_record = new_harvest_attempts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"harvest_attempts_inserted_record": harvest_attempts_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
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
            "hashed_password": hashed_password,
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


async def post_source_connections(db: Session, raw_data: schemas.PostSourceConnections):
    platform_type: str = raw_data.platform_type
    credential_data: str = raw_data.credential_data
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "is_active": is_active,
        "created_at_dt": created_at_dt,
        "platform_type": platform_type,
        "credential_data": credential_data,
    }
    new_source_connections = models.SourceConnections(**record_to_be_added)
    db.add(new_source_connections)
    db.commit()
    # db.refresh(new_source_connections)
    source_connections_inserted_record = new_source_connections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "source_connections_inserted_record": source_connections_inserted_record
        },
    }
    return res


async def put_harvest_attempts_id(db: Session, raw_data: schemas.PutHarvestAttemptsId):
    id: int = raw_data.id
    identity_record_id: int = raw_data.identity_record_id
    user_id: int = raw_data.user_id
    status: str = raw_data.status
    image_hash: str = raw_data.image_hash
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.HarvestAttempts)
    query = query.filter(and_(models.HarvestAttempts.id == id))
    harvest_attempts_edited_record = query.first()

    if harvest_attempts_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "image_hash": image_hash,
            "created_at_dt": created_at_dt,
            "identity_record_id": identity_record_id,
        }.items():
            setattr(harvest_attempts_edited_record, key, value)

        db.commit()

        # db.refresh(harvest_attempts_edited_record)

        harvest_attempts_edited_record = (
            harvest_attempts_edited_record.to_dict()
            if hasattr(harvest_attempts_edited_record, "to_dict")
            else vars(harvest_attempts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"harvest_attempts_edited_record": harvest_attempts_edited_record},
    }
    return res


async def post_identity_records(db: Session, raw_data: schemas.PostIdentityRecords):
    platform_id: str = raw_data.platform_id
    platform_type: str = raw_data.platform_type
    last_known_name: str = raw_data.last_known_name
    current_image_path: str = raw_data.current_image_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "platform_id": platform_id,
        "created_at_dt": created_at_dt,
        "platform_type": platform_type,
        "last_known_name": last_known_name,
        "current_image_path": current_image_path,
    }
    new_identity_records = models.IdentityRecords(**record_to_be_added)
    db.add(new_identity_records)
    db.commit()
    # db.refresh(new_identity_records)
    identity_records_inserted_record = new_identity_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"identity_records_inserted_record": identity_records_inserted_record},
    }
    return res


async def put_identity_records_id(db: Session, raw_data: schemas.PutIdentityRecordsId):
    id: int = raw_data.id
    platform_id: str = raw_data.platform_id
    platform_type: str = raw_data.platform_type
    last_known_name: str = raw_data.last_known_name
    current_image_path: str = raw_data.current_image_path
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.IdentityRecords)
    query = query.filter(and_(models.IdentityRecords.id == id))
    identity_records_edited_record = query.first()

    if identity_records_edited_record:
        for key, value in {
            "id": id,
            "platform_id": platform_id,
            "created_at_dt": created_at_dt,
            "platform_type": platform_type,
            "last_known_name": last_known_name,
            "current_image_path": current_image_path,
        }.items():
            setattr(identity_records_edited_record, key, value)

        db.commit()

        # db.refresh(identity_records_edited_record)

        identity_records_edited_record = (
            identity_records_edited_record.to_dict()
            if hasattr(identity_records_edited_record, "to_dict")
            else vars(identity_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"identity_records_edited_record": identity_records_edited_record},
    }
    return res


async def get_identity_records_id(db: Session, id: int):

    query = db.query(models.IdentityRecords)
    query = query.filter(and_(models.IdentityRecords.id == id))

    identity_records_one = query.first()

    identity_records_one = (
        (
            identity_records_one.to_dict()
            if hasattr(identity_records_one, "to_dict")
            else vars(identity_records_one)
        )
        if identity_records_one
        else identity_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"identity_records_one": identity_records_one},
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


async def post_profile_queue(db: Session, raw_data: schemas.PostProfileQueue):
    submitted_by_user_id: int = raw_data.submitted_by_user_id
    platform_type: str = raw_data.platform_type
    source_url: str = raw_data.source_url
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "source_url": source_url,
        "created_at_dt": created_at_dt,
        "platform_type": platform_type,
        "submitted_by_user_id": submitted_by_user_id,
    }
    new_profile_queue = models.ProfileQueue(**record_to_be_added)
    db.add(new_profile_queue)
    db.commit()
    # db.refresh(new_profile_queue)
    profile_queue_inserted_record = new_profile_queue.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_queue_inserted_record": profile_queue_inserted_record},
    }
    return res


async def put_source_connections_id(
    db: Session, raw_data: schemas.PutSourceConnectionsId
):
    id: int = raw_data.id
    platform_type: str = raw_data.platform_type
    credential_data: str = raw_data.credential_data
    is_active: int = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SourceConnections)
    query = query.filter(and_(models.SourceConnections.id == id))
    source_connections_edited_record = query.first()

    if source_connections_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "created_at_dt": created_at_dt,
            "platform_type": platform_type,
            "credential_data": credential_data,
        }.items():
            setattr(source_connections_edited_record, key, value)

        db.commit()

        # db.refresh(source_connections_edited_record)

        source_connections_edited_record = (
            source_connections_edited_record.to_dict()
            if hasattr(source_connections_edited_record, "to_dict")
            else vars(source_connections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"source_connections_edited_record": source_connections_edited_record},
    }
    return res


async def put_profile_queue_id(db: Session, raw_data: schemas.PutProfileQueueId):
    id: int = raw_data.id
    submitted_by_user_id: int = raw_data.submitted_by_user_id
    platform_type: str = raw_data.platform_type
    source_url: str = raw_data.source_url
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProfileQueue)
    query = query.filter(and_(models.ProfileQueue.id == id))
    profile_queue_edited_record = query.first()

    if profile_queue_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "source_url": source_url,
            "created_at_dt": created_at_dt,
            "platform_type": platform_type,
            "submitted_by_user_id": submitted_by_user_id,
        }.items():
            setattr(profile_queue_edited_record, key, value)

        db.commit()

        # db.refresh(profile_queue_edited_record)

        profile_queue_edited_record = (
            profile_queue_edited_record.to_dict()
            if hasattr(profile_queue_edited_record, "to_dict")
            else vars(profile_queue_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_queue_edited_record": profile_queue_edited_record},
    }
    return res


async def delete_profile_queue_id(db: Session, id: int):

    query = db.query(models.ProfileQueue)
    query = query.filter(and_(models.ProfileQueue.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profile_queue_deleted = record_to_delete.to_dict()
    else:
        profile_queue_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_queue_deleted": profile_queue_deleted},
    }
    return res


async def get_profile_queue_id(db: Session, id: int):

    query = db.query(models.ProfileQueue)
    query = query.filter(and_(models.ProfileQueue.id == id))

    profile_queue_one = query.first()

    profile_queue_one = (
        (
            profile_queue_one.to_dict()
            if hasattr(profile_queue_one, "to_dict")
            else vars(profile_queue_one)
        )
        if profile_queue_one
        else profile_queue_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profile_queue_one": profile_queue_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    hashed_password: str = raw_data.hashed_password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "hashed_password": hashed_password,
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


async def delete_harvest_attempts_id(db: Session, id: int):

    query = db.query(models.HarvestAttempts)
    query = query.filter(and_(models.HarvestAttempts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        harvest_attempts_deleted = record_to_delete.to_dict()
    else:
        harvest_attempts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"harvest_attempts_deleted": harvest_attempts_deleted},
    }
    return res


async def delete_identity_records_id(db: Session, id: int):

    query = db.query(models.IdentityRecords)
    query = query.filter(and_(models.IdentityRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        identity_records_deleted = record_to_delete.to_dict()
    else:
        identity_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"identity_records_deleted": identity_records_deleted},
    }
    return res


async def delete_source_connections_id(db: Session, id: int):

    query = db.query(models.SourceConnections)
    query = query.filter(and_(models.SourceConnections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        source_connections_deleted = record_to_delete.to_dict()
    else:
        source_connections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"source_connections_deleted": source_connections_deleted},
    }
    return res
