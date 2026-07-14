import datetime

events = {}  #create a empty dictionary to save events

def add_event():
    
    event_name = input("Enter the event Name: ")

    date_input = input('Enter the event date (YYYY-MM-DD) : ')

    try:
        event_date = datetime.datetime.strptime(date_input, "%Y-%m-%d").date()

        events[event_name] = event_date
        print('Event successfully added!')

    except ValueError:
        print('Invalide date format. Please use date format (YYYY-MM-DD)')
    return 


def get_event_date(item):
    return item[1]

def list_events():

    if len(events) == 0 :
        print('NO Events')
        return 
    
    print("List of events are:")
    sorted_events = sorted(events.items(), key=get_event_date)
    print ('sorted_events', sorted_events)

    for event_name, event_date in sorted_events:
        today = datetime.date.today()
        days_remaining=(event_date - today).days

        print(event_name, "-", event_date, '-', days_remaining, 'days remaining')

def main():

    while True:

        # Display the menu
        print("\nEvent Management System")
        print("1. Add Event")
        print("2. List Events")
        print("3. Quit")

        # Get the user's choice
        choice = input("Enter your choice: ")

        # Call the appropriate function
        if choice == "1":
            add_event()

        elif choice == "2":
            list_events()

        elif choice == "3":
            print("Program ended.")
            break

        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()
        