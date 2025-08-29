from queue import PriorityQueue

class Donor:
    def __init__(self, name, blood_group, city, mobile, available=True):
        self.name = name
        self.blood_group = blood_group
        self.city = city
        self.mobile = mobile
        self.available = available

    def display(self):
        return {
            "name": self.name,
            "blood_group": self.blood_group,
            "city": self.city,
            "mobile": self.mobile,
            "available": self.available
        }


class Recipient:
    def __init__(self, name, blood_group, city, urgency=3):
        self.name = name
        self.blood_group = blood_group
        self.city = city
        self.urgency = urgency
        self.processed = False

    def display(self):
        return {
            "name": self.name,
            "blood_group": self.blood_group,
            "city": self.city,
            "urgency": self.urgency
        }


class Manager:
    def __init__(self):
        self.donors_by_bg = {}
        self.urgent_recipients = PriorityQueue()

    def add_donor(self, donor):
        bg = donor.blood_group
        if bg not in self.donors_by_bg:
            self.donors_by_bg[bg] = []
        self.donors_by_bg[bg].append(donor)

    def add_recipient(self, recipient, urgency=3):
        recipient.urgency = urgency
        self.urgent_recipients.put((-urgency, recipient))

    def is_compatible(self, donor_bg, recipient_bg):
        compatibility = {
            "A+": ["A+", "A-", "O+", "O-"],
            "A-": ["A-", "O-"],
            "B+": ["B+", "B-", "O+", "O-"],
            "B-": ["B-", "O-"],
            "AB+": ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
            "AB-": ["A-", "B-", "AB-", "O-"],
            "O+": ["O+", "O-"],
            "O-": ["O-"]
        }
        return donor_bg in compatibility.get(recipient_bg, [])

    def matches(self, recipient):
        compatible = []
        for bg, donors in self.donors_by_bg.items():
            if self.is_compatible(bg, recipient.blood_group):
                for donor in donors:
                    if donor.city.lower() == recipient.city.lower() and donor.available:
                        compatible.append(donor)
        return compatible

    def process_next_recipient(self):
        if self.urgent_recipients.empty():
            return None
        urgency, recipient = self.urgent_recipients.get()
        urgency = -urgency
        matches = self.matches(recipient)
        recipient.processed = True
        return {
            "recipient": recipient.display(),
            "matches": [d.display() for d in matches] if matches else ["No compatible donors found"]
        }
