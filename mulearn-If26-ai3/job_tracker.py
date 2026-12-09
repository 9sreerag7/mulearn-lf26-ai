
import json
from datetime import date
from collections import Counter

DATA_FILE = "applications.json"
REPORT_FILE = "tracker_report.txt"

VALID_STATUSES = ["Applied", "Interview", "Selected", "Rejected"]


def load_applications():
    """Load applications from the JSON file."""
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Application data file not found.")
        return []
    except json.JSONDecodeError:
        print("Application data file contains invalid JSON.")
        return []


def save_applications(applications):
    """Save applications to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(applications, file, indent=4)


def add_application(applications):
    """Add a new job application."""
    company = input("Enter company name: ").strip()
    role = input("Enter job role: ").strip()

    if not company or not role:
        print("Company and role cannot be empty.")
        return

    print("Available statuses:", ", ".join(VALID_STATUSES))
    status = input("Enter application status: ").strip().title()

    if status not in VALID_STATUSES:
        print("Invalid status.")
        return

    application_date = input(
        "Enter application date (YYYY-MM-DD), or press Enter for today: "
    ).strip()

    if not application_date:
        application_date = date.today().isoformat()
    else:
        try:
            date.fromisoformat(application_date)
        except ValueError:
            print("Invalid date format.")
            return

    new_id = max(
        (app.get("id", 0) for app in applications),
        default=0
    ) + 1

    application = {
        "id": new_id,
        "company": company,
        "role": role,
        "status": status,
        "application_date": application_date
    }

    applications.append(application)
    save_applications(applications)

    print(f"Application added successfully! ID: {new_id}")


def search_by_status(applications):
    """Search applications by status."""
    status = input(
        "Enter status (Applied/Interview/Selected/Rejected): "
    ).strip().title()

    if status not in VALID_STATUSES:
        print("Invalid status.")
        return

    results = [
        app for app in applications
        if app["status"] == status
    ]

    display_applications(results)


def search_by_company(applications):
    """Search applications by company name."""
    company = input("Enter company name: ").strip().lower()

    results = [
        app for app in applications
        if company in app["company"].lower()
    ]

    display_applications(results)


def display_applications(applications):
    """Display application details."""
    if not applications:
        print("No matching applications found.")
        return

    print("\n--- APPLICATION DETAILS ---")

    for app in applications:
        print(f"\nID: {app['id']}")
        print(f"Company: {app['company']}")
        print(f"Role: {app['role']}")
        print(f"Status: {app['status']}")
        print(f"Application Date: {app['application_date']}")


def update_status(applications):
    """Update the status of an existing application."""
    try:
        app_id = int(input("Enter application ID to update: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return

    application = next(
        (app for app in applications if app["id"] == app_id),
        None
    )

    if application is None:
        print("Application not found.")
        return

    print("Current status:", application["status"])
    print("Available statuses:", ", ".join(VALID_STATUSES))

    new_status = input("Enter new status: ").strip().title()

    if new_status not in VALID_STATUSES:
        print("Invalid status.")
        return

    application["status"] = new_status
    save_applications(applications)

    print("Application status updated successfully!")


def generate_summary(applications):
    """Generate application counts and interview-stage details."""
    status_counts = Counter(
        app["status"] for app in applications
    )

    interview_applications = [
        app for app in applications
        if app["status"] == "Interview"
    ]

    summary = []
    summary.append("JOB APPLICATION SUMMARY")
    summary.append("=" * 40)
    summary.append(f"Total Applications: {len(applications)}")
    summary.append("")

    for status in VALID_STATUSES:
        summary.append(
            f"{status}: {status_counts.get(status, 0)}"
        )

    summary.append("")
    summary.append("APPLICATIONS AT INTERVIEW STAGE")
    summary.append("-" * 40)

    if interview_applications:
        for app in interview_applications:
            summary.append(
                f"{app['company']} - {app['role']} "
                f"(ID: {app['id']})"
            )
    else:
        summary.append("No applications are currently at Interview stage.")

    return "\n".join(summary)


def generate_report(applications):
    """Save all applications and summary to a text file."""
    report = [
        "PERSONAL JOB APPLICATION TRACKER",
        f"Report Date: {date.today().isoformat()}",
        "=" * 50,
        "",
        "ALL JOB APPLICATIONS",
        "-" * 50
    ]

    if applications:
        for app in applications:
            report.extend([
                f"ID: {app['id']}",
                f"Company: {app['company']}",
                f"Role: {app['role']}",
                f"Status: {app['status']}",
                f"Application Date: {app['application_date']}",
                "-" * 30
            ])
    else:
        report.append("No applications recorded.")

    report.extend([
        "",
        generate_summary(applications)
    ])

    with open(REPORT_FILE, "w") as file:
        file.write("\n".join(report))

    print(f"\nReport saved successfully to {REPORT_FILE}.")


def main():
    applications = load_applications()

    while True:
        print("\n" + "=" * 40)
        print("PERSONAL JOB APPLICATION TRACKER")
        print("=" * 40)
        print("1. View all applications")
        print("2. Add new application")
        print("3. Search by status")
        print("4. Search by company")
        print("5. Update application status")
        print("6. View summary")
        print("7. Generate report")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_applications(applications)

        elif choice == "2":
            add_application(applications)

        elif choice == "3":
            search_by_status(applications)

        elif choice == "4":
            search_by_company(applications)

        elif choice == "5":
            update_status(applications)

        elif choice == "6":
            print("\n" + generate_summary(applications))

        elif choice == "7":
            generate_report(applications)

        elif choice == "8":
            generate_report(applications)
            print("Thank you for using Job Application Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
