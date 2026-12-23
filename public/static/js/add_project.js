
const addChecklistButton = document.getElementById("add-checklist-button");
const addChecklistForm = document.getElementById("add-checklist-form");
const checklistTaskName = document.getElementById("checklist-task-name");
const saveChecklistButton = document.getElementById("save-checklist-button");
const cancelChecklistButton = document.getElementById("cancel-checklist-button");
const checklistItemsContainer = document.getElementById("checklist-item-container");

// Open checklist input
addChecklistButton.addEventListener("click", function() {
    addChecklistButton.hidden = true;
    addChecklistForm.hidden = false;

    checklistTaskName.focus();
});

// Cancel adding an item
cancelChecklistButton.addEventListener("click", function() {
    checklistTaskName.value = "";

    addChecklistForm.hidden = true;
    addChecklistButton.hidden = false;
});

// Save checklist item
saveChecklistButton.addEventListener("click", function() {
    const taskName = checklistTaskName.value.trim();

    // Validate input
    if (!taskName) {
        alert("Task name cannot be empty!");
        return;
    }

    // Create parent container
    const finalchecklist = document.createElement("div");
    finalchecklist.className = "checklist-item";

    // Create visible checklist text
    const inputchecklist = document.createElement("p");
    inputchecklist.textContent = taskName;

    // Create hidden input for Flask
    const checklistitem = document.createElement("input");
    checklistitem.type = "hidden";
    checklistitem.name = "checklist-items";
    checklistitem.value = taskName;

    // Create delete button
    const deleteButton = document.createElement("button");
    deleteButton.type = "button";
    deleteButton.className = "checklist-delete-button";
    deleteButton.textContent = "Delete";

    // Put elements inside the parent container
    finalchecklist.appendChild(inputchecklist);
    finalchecklist.appendChild(checklistitem);
    finalchecklist.appendChild(deleteButton);

    // Delete checklist item
    deleteButton.addEventListener("click", function() {
        finalchecklist.remove();
    });

    // Display checklist item
    checklistItemsContainer.appendChild(finalchecklist);

    // Reset input and close form
    checklistTaskName.value = "";
    addChecklistForm.hidden = true;
    addChecklistButton.hidden = false;
});
