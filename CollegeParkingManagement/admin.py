from models import create_person, create_vehicle, list_slots
from allocate import allocate_slot_to_vehicle, revoke_allocation

def register_person_and_vehicle():
    name = input('Name: ')
    role = input('Role (student/faculty): ')
    email = input('Email: ')
    pid = create_person(name, role, email)
    reg_no = input('Vehicle reg number: ')
    vtype = input('Type (car/bike/other): ')
    vid = create_vehicle(reg_no, pid, vtype)
    print('Created person', pid, 'vehicle', vid)

def show_slots():
    for s in list_slots():
        print(f"{s['id']} - {s['zone']}/{s['slot_label']} - {s['status']}")

def admin_menu():
    while True:
        print('\n1) Register person+vehicle\n2) Show slots\n3) Allocate slot\n4) Revoke slot\n5) Exit')
        choice = input('> ')
        if choice == '1':
            register_person_and_vehicle()
        elif choice == '2':
            show_slots()
        elif choice == '3':
            slot = int(input('Slot id: '))
            vehicle = int(input('Vehicle id: '))
            try:
                print('Allocated id:', allocate_slot_to_vehicle(slot, vehicle))
            except Exception as e:
                print('Error:', e)
        elif choice == '4':
            slot = int(input('Slot id: '))
            try:
                print('Revoked id:', revoke_allocation(slot))
            except Exception as e:
                print('Error:', e)
        else:
            break

if __name__ == '__main__':
    admin_menu()
