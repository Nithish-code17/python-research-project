import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)


def add_contact():
    contacts = load_contacts()

    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email: ").strip()

    contact = {
        "id": len(contacts) + 1,
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)
    print("✅ Contact Added Successfully!")


def view_contacts():
    contacts = load_contacts()

    if not contacts:
        print("⚠️ No contacts found.")
        return

    print("\n📌 Contact List:")
    for c in contacts:
        print(f"ID: {c['id']} | Name: {c['name']} | Phone: {c['phone']} | Email: {c['email']}")


def search_contact():
    contacts = load_contacts()
    keyword = input("Enter name or phone to search: ").strip().lower()

    found = False
    for c in contacts:
        if keyword in c["name"].lower() or keyword in c["phone"]:
            print(f"✅ Found: {c}")
            found = True

    if not found:
        print("❌ No contact found.")


def delete_contact():
    contacts = load_contacts()
    view_contacts()

    if not contacts:
        return

    try:
        contact_id = int(input("Enter Contact ID to delete: "))
    except:
        print("❌ Invalid ID")
        return

    new_contacts = [c for c in contacts if c["id"] != contact_id]

    # Reassign IDs
    for i, c in enumerate(new_contacts, start=1):
        c["id"] = i

    save_contacts(new_contacts)
    print("✅ Contact Deleted Successfully!")


def update_contact():
    contacts = load_contacts()
    view_contacts()

    if not contacts:
        return

    try:
        contact_id = int(input("Enter Contact ID to update: "))
    except:
        print("❌ Invalid ID")
        return

    for c in contacts:
        if c["id"] == contact_id:
            print("Leave blank to keep old value.")
            new_name = input(f"New Name ({c['name']}): ").strip()
            new_phone = input(f"New Phone ({c['phone']}): ").strip()
            new_email = input(f"New Email ({c['email']}): ").strip()

            if new_name:
                c["name"] = new_name
            if new_phone:
                c["phone"] = new_phone
            if new_email:
                c["email"] = new_email

            save_contacts(contacts)
            print("✅ Contact Updated Successfully!")
            return

    print("❌ Contact ID not found.")


def main():
    while True:
        print("\n========== CONTACT MANAGER APP ==========")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("✅ Exiting... Thank you!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
