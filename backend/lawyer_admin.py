"""Feature 3: Admin updates lawyer availability (UML Iteration 4: Administrator.manageLawyers).
Availability is saved to data/lawyers.json, so matching uses the new value immediately."""
import json

LAWYERS_PATH = "data/lawyers.json"


def set_lawyer_availability(lawyer_id, available, path=LAWYERS_PATH):
    """Mark one lawyer as available (True) or busy (False).
    Returns the updated lawyer record, or None if no lawyer has that id."""
    if not isinstance(available, bool):
        raise ValueError("available must be true or false.")
    with open(path) as f:
        rows = json.load(f)
    for row in rows:
        if row["lawyer_id"] == lawyer_id:
            row["available"] = available
            with open(path, "w") as f:
                json.dump(rows, f, indent=2)
            return row
    return None
