function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) {
        return parts.pop().split(';').shift();
    }
    return null;
}

async function createTask(event) {
    event.preventDefault();
    const rawRequest = document.getElementById("raw_request").value.trim();
    const returningCustomer = document.getElementById("returning_customer").checked;

    if (!rawRequest) {
        alert("Please enter a request first.");
        return;
    }

    const response = await fetch("/api/tasks/create/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCookie("csrftoken"),
        },
        body: JSON.stringify({
            raw_request: rawRequest,
            returning_customer: returningCustomer,
        }),
    });

    if (!response.ok) {
        const error = await response.json();
        alert(error.error || "Could not create task.");
        return;
    }

    window.location.reload();
}

async function updateTaskStatus(taskId, status) {
    const response = await fetch(`/api/tasks/${taskId}/status/`, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCookie("csrftoken"),
        },
        body: JSON.stringify({ status }),
    });

    if (!response.ok) {
        alert("Unable to update task status.");
        return;
    }

    window.location.reload();
}

async function refreshAnalytics() {
    const response = await fetch("/api/dashboard/analytics/");
    if (!response.ok) {
        return;
    }
    const data = await response.json();
    const ids = {
        total_tasks: "total-tasks",
        pending_tasks: "pending-tasks",
        in_progress_tasks: "in-progress-tasks",
        completed_tasks: "completed-tasks",
        high_risk_tasks: "high-risk-tasks",
    };
    Object.entries(ids).forEach(([key, id]) => {
        const el = document.getElementById(id);
        if (el) {
            el.textContent = data[key];
        }
    });
}

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("request-form");
    if (form) {
        form.addEventListener("submit", createTask);
    }

    document.querySelectorAll("[data-sample]").forEach((button) => {
        button.addEventListener("click", () => {
            const textarea = document.getElementById("raw_request");
            if (textarea) {
                textarea.value = button.dataset.sample;
                textarea.focus();
            }
        });
    });

    document.querySelectorAll("[data-task-id]").forEach((row) => {
        const taskId = row.getAttribute("data-task-id");
        row.querySelectorAll("button[data-status]").forEach((button) => {
            button.addEventListener("click", () => updateTaskStatus(taskId, button.dataset.status));
        });
    });

    refreshAnalytics();
});
