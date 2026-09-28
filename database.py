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
    supabase.table("projects").insert({
        "name": name,
        "description": description,
        "status": status,
        "priority": priority,
        "deadline": deadline
    }).execute()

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

if __name__ == "__main__":
    delete_project(1)

    response = supabase.table("projects").select("*").execute()
    print(response.data)