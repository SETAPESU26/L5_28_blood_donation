"""Blood donation management system with basic donor eligibility checks."""

from datetime import date, timedelta
import subprocess
import tempfile


BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-")
DONATION_INTERVAL_DAYS = 90
MINIMUM_DONOR_AGE = 18
MAXIMUM_DONOR_AGE = 65

# Blood groups a patient can receive red blood cells from.
COMPATIBLE_DONORS = {
    "A+": ("A+", "A-", "O+", "O-"),
    "A-": ("A-", "O-"),
    "B+": ("B+", "B-", "O+", "O-"),
    "B-": ("B-", "O-"),
    "O+": ("O+", "O-"),
    "O-": ("O-",),
    "AB+": BLOOD_GROUPS,
    "AB-": ("AB-", "A-", "B-", "O-"),
}


donors = []
stock = {blood_group: 0 for blood_group in BLOOD_GROUPS}


def register_donor(
    donor_name,
    blood_group,
    age,
    last_donation=None,
    notes=None,
):
    """Register an eligible donor and return whether registration succeeded."""
    if notes is None:
        notes = []

    if blood_group not in stock:
        raise ValueError("Unknown blood group")

    if age < MINIMUM_DONOR_AGE or age > MAXIMUM_DONOR_AGE:
        notes.append(f"{donor_name} is not eligible because of age")
        return False

    donors.append(
        {
            "name": donor_name,
            "group": blood_group,
            "last": last_donation,
        }
    )
    return True


def can_donate(donor):
    """Return whether a donor has completed the required donation gap."""
    if donor["last"] is None:
        return True
    return date.today() - donor["last"] >= timedelta(
        days=DONATION_INTERVAL_DAYS
    )


def record_donation(donor_name, units=1):
    """Record a donation for an eligible donor."""
    if units <= 0:
        raise ValueError("Donation units must be a positive number")

    for donor in donors:
        if donor["name"] == donor_name and can_donate(donor):
            stock[donor["group"]] += units
            donor["last"] = date.today()
            return True
    return False


def units_for(patient_group):
    """Return the stock compatible with the patient's blood group."""
    if patient_group not in COMPATIBLE_DONORS:
        return 0
    return sum(stock[group] for group in COMPATIBLE_DONORS[patient_group])


def is_universal_donor(blood_group):
    """Return whether the blood group is the universal red-cell donor."""
    return blood_group == "O-"


def is_universal_recipient(blood_group):
    """Return whether the blood group is the universal red-cell recipient."""
    return blood_group == "AB+"


def low_stock(threshold=2):
    """Return blood groups whose stock is below the supplied threshold."""
    if threshold < 0:
        raise ValueError("Stock threshold cannot be negative")
    return [group for group, units in stock.items() if units < threshold]


def donor_sheet_path():
    """Create a secure temporary CSV file and return its path."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", prefix="donors_", delete=False
    ) as temporary_file:
        return temporary_file.name


def notify_donors(phone_list):
    """Pass phone numbers safely to the optional send-sms command.

    The external 'send-sms' utility must be installed and configured for this
    helper to send messages. Arguments are passed without invoking a shell.
    """
    if not phone_list:
        return False

    try:
        result = subprocess.run(
            ["send-sms", *phone_list],
            check=False,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        return False

    return result.returncode == 0


def main():
    """Run a short demonstration of the blood donation system."""
    register_donor("Arjun", "O+", 25)
    register_donor("Priya", "A+", 30, date.today() - timedelta(days=30))
    register_donor("Old Donor", "B+", 70)
    register_donor("Farah", "O-", 41)

    record_donation("Arjun", 2)
    record_donation("Priya")
    record_donation("Farah")

    print("Stock:", stock)
    print("Units for an A+ patient:", units_for("A+"))
    print("Units for a Z+ patient:", units_for("Z+"))
    print("Is O- universal?", is_universal_donor("O-"))
    print("Low stock groups:", low_stock())

    eligible_donors = [donor["name"] for donor in donors if can_donate(donor)]
    print("Donors eligible today:", eligible_donors)


if __name__ == "__main__":
    main()
