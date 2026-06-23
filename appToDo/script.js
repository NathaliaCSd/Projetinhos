const inputBox = document.getElementById("input_box");
const listContainer = document.getElementById("list-container");
const completedCounterEl = document.getElementById("completed-counter");
const uncompletedCounterEl = document.getElementById("uncompleted-counter");

function addTask() {
    const taskText = inputBox.value.trim();
    if (!taskText) {
        alert("Please write down a task");
        return;
    }

    const li = document.createElement("li");

    const label = document.createElement("label");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    const span = document.createElement("span");
    span.textContent = taskText;
    label.appendChild(checkbox);
    label.appendChild(span);

    const editBtn = document.createElement("span");
    editBtn.className = "edit-btn";
    editBtn.textContent = "Edit";

    const deleteBtn = document.createElement("span");
    deleteBtn.className = "delete-btn";
    deleteBtn.textContent = "Delete";

    li.appendChild(label);
    li.appendChild(editBtn);
    li.appendChild(deleteBtn);
    listContainer.appendChild(li);

    inputBox.value = "";

    checkbox.addEventListener("change", function () {
        li.classList.toggle("completed", checkbox.checked);
        updateCounters();
    });

    editBtn.addEventListener("click", function () {
        const updated = prompt("Edit task:", span.textContent);
        if (updated !== null) {
            span.textContent = updated;
            li.classList.remove("completed");
            checkbox.checked = false;
            updateCounters();
        }
    });

    deleteBtn.addEventListener("click", function () {
        if (confirm("Are you sure you want to delete this task?")) {
            li.remove();
            updateCounters();
        }
    });

    updateCounters();
}

function updateCounters() {
    const completedTasks = document.querySelectorAll("#list-container li.completed").length;
    const totalTasks = document.querySelectorAll("#list-container li").length;
    const uncompletedTasks = totalTasks - completedTasks;

    completedCounterEl.textContent = completedTasks;
    uncompletedCounterEl.textContent = uncompletedTasks;
}

// Allow adding task by pressing Enter
inputBox.addEventListener("keydown", function (e) {
    if (e.key === "Enter") addTask();
});

