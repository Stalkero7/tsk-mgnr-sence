# UPDATED BLUEPRINT: Django Task & Project Manager (Completion Phase)

## 1. Project Status Summary (COMPLETED)
The following core components are already implemented and functional:
* **Environment:** Django 6.0 installed in a Windows virtual environment (`venv`).
* **Models:** `Project` and `Task` models with appropriate ForeignKeys and `related_name` attributes.
* **Admin:** Full registration and customization of `ProjectAdmin` and `TaskAdmin`.
* **Auth:** Built-in login/logout system with custom templates and protected views (`LoginRequiredMixin`).
* **Core Views:** `ProjectListView`, `ProjectDetailView`, and `ProjectCreateView`.
* **Forms:** `ProjectForm` and `TaskForm` with custom `due_date` validation.
* **Templates:** Modular layout using `base.html` with block inheritance.

## 2. Agent Objective: Phase 2 (REMAINDER)
[cite_start]The AI agent must execute the following steps to fulfill the Module #6 requirements[cite: 657, 658].

### STEP A: Complete Task CRUD (Update & Delete)
[cite_start]**Goal:** Allow users to manage the lifecycle of tasks from the frontend[cite: 690].
* **Views:** Implement `TaskUpdateView` and `TaskDeleteView`.
* **Logic:** Use `get_success_url` to redirect users back to the specific `ProjectDetailView` after an edit or deletion.
* **Templates:** * Reuse `task_form.html` for updates.
    * [cite_start]Create `task_confirm_delete.html` for safe deletions[cite: 678].
* **Integration:** Update `project_detail.html` to include "Edit" and "Delete" links next to each task.

### STEP B: Unit Testing Suite
[cite_start]**Goal:** Ensure the application is secure and stable[cite: 679, 680, 696].
* **File:** Create or update `tasks/tests.py`.
* **Model Tests:** Verify `Project` and `Task` creation logic.
* [cite_start]**Form Tests:** Test the `clean_due_date` validation to ensure past dates are rejected[cite: 684].
* [cite_start]**View Tests:** * Verify that unauthenticated users are redirected to login[cite: 677].
    * [cite_start]Verify that users can only see projects they own (Security Validation)[cite: 655].

### STEP C: Final Security & Validation Check
[cite_start]**Goal:** Meet all functional and technical criteria[cite: 683, 688].
* [cite_start]Ensure `{% csrf_token %}` is present in the new delete confirmation form[cite: 676, 693].
* [cite_start]Verify that redirects post-login and logout function according to `settings.py`[cite: 661].

### STEP D: Project Documentation
[cite_start]**Goal:** Provide clear instructions for external developers[cite: 680, 697, 727].
* **File:** Create a comprehensive `README.md`.
* **Contents:**
    * **Setup:** Step-by-step guide for `venv`, `pip install`, and `migrate`.
    * **Usage:** Instructions for creating a `superuser` and using the Task Manager.
    * **Structure:** Brief explanation of the MTV (Model-Template-View) organization.

## 3. Execution Constraints for the Agent
* **Language:** English only for all code and comments.
* **Style:** Modular, self-explanatory code with step-by-step implementation.
* **Context:** Do not modify existing working logic unless necessary for the new views.