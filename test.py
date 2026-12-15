from database import update_checklist_item, calculate_project_progress

update_checklist_item(5, True)

result = calculate_project_progress(2)
print(result)