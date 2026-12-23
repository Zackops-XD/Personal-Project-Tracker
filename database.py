import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_SECRET_KEY
)

## Create Database is in Supabase

def add_project(name, description, status, priority, deadline):
    response = supabase.table("projects").insert({
        "name": name,
        "description": description,
        "status": status,
        "priority": priority,
        "deadline": deadline
    }).execute()

    return response.data

def get_projects():
    response = supabase.table("projects").select("*").execute()
    return response.data

def update_project(project_id, name, description, status, priority, deadline):
    supabase.table("projects").update({
        "name": name,
        "description": description,
        "status": status,
        "priority": priority,
        "deadline": deadline
    }).eq("id", project_id).execute()

def get_project(project_id):
    response = (
        supabase
        .table("projects")
        .select("*")
        .eq("id", project_id)
        .single()
        .execute()
    )

    return response.data

def delete_project(project_id):
    supabase.table("projects").delete().eq(
        "id", project_id
    ).execute()

## Checklist Configurations

def get_checklist_items(project_id):
    response = (
        supabase.table("project_checklists")
        .select("*")
        .eq("project_id", project_id)
        .order("id", desc=False)
        .execute()
    )
    return response.data

def add_checklist_item(project_id, task_name):
    response = (
        supabase.table("project_checklists")
        .insert({
            "project_id": project_id,
            "task_name": task_name
        })
        .execute()
    )

    return response.data

def update_checklist_item(item_id, is_completed):
    response = (
    supabase.table("project_checklists").update({
            "is_completed": is_completed
        }).eq("id", item_id).execute()
    )

    return response.data

def delete_checklist_item(item_id):
    response = (
        supabase.table("project_checklists")
        .delete()
        .eq("id", item_id)
        .execute()
    )

    return response.data

def edit_checklist_item(item_id, task_name):
    response = (
        supabase.table("project_checklists")
        .update({
            "task_name": task_name
        })
        .eq("id", item_id)
        .execute()
    )

    return response.data

def calculate_project_progress(project_id):
    checklist_items = get_checklist_items(project_id)

    total_items = len(checklist_items)

    completed_items = 0
    for checklist in checklist_items:
        if checklist["is_completed"] == True:
            completed_items += 1

    if total_items == 0:
        progress = 0
    else:
        progress = (completed_items / total_items) * 100

    return {
        "total_items": total_items,
        "completed_items": completed_items,
        "progress": progress
    }
