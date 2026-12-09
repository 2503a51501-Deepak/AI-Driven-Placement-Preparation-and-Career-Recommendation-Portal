import sys
from pathlib import Path
from pymongo import MongoClient

def inspect_database():
    print("==================================================")
    print("  LIVE MONGODB DATABASE INSPECTION")
    print("  Database: ai_placement_portal")
    print("==================================================")

    try:
        client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000)
        client.admin.command('ping')
        db = client["ai_placement_portal"]
    except Exception as e:
        print(f"[!] Could not connect to MongoDB: {e}")
        return

    collections = db.list_collection_names()
    print(f"\nFound {len(collections)} Collections in database:\n")

    for col_name in sorted(collections):
        count = db[col_name].count_documents({})
        print(f"  * {col_name.ljust(25)} : {count} documents")

    print("\n--------------------------------------------------")
    print("  RECENT REGISTERED USERS:")
    print("--------------------------------------------------")
    for u in db["users"].find().sort("created_at", -1).limit(5):
        print(f"  - Name: {u.get('name', 'N/A').ljust(22)} | Email: {u.get('email', 'N/A').ljust(26)} | Role: {u.get('role', 'N/A')}")

    print("\n--------------------------------------------------")
    print("  STUDENT PROFILES & CGPA:")
    print("--------------------------------------------------")
    for s in db["student_profiles"].find().limit(5):
        print(f"  - {s.get('full_name', 'N/A').ljust(20)} | CGPA: {str(s.get('cgpa', 'N/A')).ljust(5)} | Readiness: {str(s.get('placement_readiness_score', 0))}% | Dept: {s.get('department', 'CSE')}")

    print("\n--------------------------------------------------")
    print("  CAMPUS JOB APPLICATIONS SUBMITTED:")
    print("--------------------------------------------------")
    apps = list(db["applications"].find().limit(5))
    if apps:
        for a in apps:
            print(f"  - Student: {a.get('student_name', 'N/A').ljust(18)} -> Applied for: {a.get('job_title', 'N/A')} at {a.get('company_name', 'N/A')}")
    else:
        print("  (No applications submitted yet. Apply for a job in the frontend to see it here!)")

    print("\n==================================================")

if __name__ == "__main__":
    inspect_database()
