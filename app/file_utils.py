import csv


def save_cases_to_csv(cases, filename="data/cases.csv"):
    """
    Save a list of case dictionaries to a single CSV file.
    Each row represents one case-party-linked_case combination.
    """
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        # Define CSV headers
        headers = [
            "Case",
            "Department",
            "Division",
            "Case Status",
            "File Date",
            "Judge Name",
            "Private Attorney",
            "Linked Case Number",
            "Linked Case Direction",
            "Linked Case Open",
            "Party Name / DOB / DL / ID #",
            "Party Type / Race / Sex",
            "Party Address",
        ]
        writer.writerow(headers)

        for case in cases:
            case_summary = case.get("case_summary", {})
            linked_cases = case.get("linked_cases", []) or [
                {}
            ]  # Ensure at least one dict
            parties = case.get("parties", []) or [{}]  # Ensure at least one dict

            for linked in linked_cases:
                for party in parties:
                    writer.writerow(
                        [
                            case.get("case", ""),
                            case_summary.get("Department", ""),
                            case_summary.get("Division", ""),
                            case_summary.get("Case Status", ""),
                            case_summary.get("File Date", ""),
                            case_summary.get("Judge Name", ""),
                            case_summary.get("Private Attorney", ""),
                            linked.get("Case Number", ""),
                            linked.get("Direction", ""),
                            linked.get("Open Case", ""),
                            party.get("Name / DOB / DL / ID #", ""),
                            party.get("Party Type\nRace / Sex", ""),
                            party.get("Address", ""),
                        ]
                    )
