
# Obstacle Log – Personal Job Application Tracker

## Challenge 1: Managing Application Data
**Problem:** Keeping multiple job applications organised with their company, role, status and application date.

**Solution:** Used a list of dictionaries to store application records and JSON to maintain the data between program runs.

## Challenge 2: Searching Applications
**Problem:** Finding applications based on company name or application status.

**Solution:** Implemented separate search functions using Python list comprehensions.

## Challenge 3: Updating Application Status
**Problem:** Identifying the correct application before changing its status.

**Solution:** Assigned a unique ID to every application and used it to locate and update records.

## Challenge 4: Maintaining Data
**Problem:** Application data could be lost when the program was closed.

**Solution:** Implemented JSON file handling to save updated application data.

## Challenge 5: Generating Insights
**Problem:** Calculating the number of applications in each stage and identifying interview opportunities.

**Solution:** Used Python's Counter to count statuses and list comprehensions to identify interview-stage applications.

## Challenge 6: Generating a Report
**Problem:** Keeping a readable record of all applications and their summary.

**Solution:** Used Python text-file handling to generate tracker_report.txt.
