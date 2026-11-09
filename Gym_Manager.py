
# class Athletes:
#     def __init__(self, name, weight, session, stage):
#         self.name = str(name)
#         self.weight = int(weight)
#         self.session = int(session)
#         self.stage = str(stage)

# athletes_list = []

# f = open("athletes.txt", "r")

# for line in f:
#     parts = line.strip().split(",")
#     athletes_list.append(parts)


# def heaviest_athlete(athletes_list):
#     heaviest = 0
#     for athlete in athletes_list:
#         if int(athlete[1]) > heaviest:
#             heaviest = int(athlete[1])
#             name = athlete[0]
#     return name, heaviest
#     print(f"The heaviest athlete is {name} with a weight of {heaviest} kg.")

# def find_athlete_by_name(athletes_list, name):
#     for athlete in athletes_list:
#         if athlete[0].lower() == name.lower():
#             return athlete
#     return None
#     print(f"Athlete {name} not found.")

# def filter_athletes():
#     filter_stage = input("Enter the stage you want to filter by: ")
#     return [athlete for athlete in athletes_list if athlete[3] == filter_stage]
#     filter_trainingplan = input("Enter the training plan you want to filter by: ")
#     return [athlete for athlete in athletes_list if athlete[2] == filter_trainingplan]

# def count_athletes_by_stage(athletes_list):
#     #return a list of athletes in the given stage

# #def export_athletes_to_txt(athletes_list):
#     #export the athletes list to a text file who attended more than a number of sessions
#     return

# def io_audit(athletes_list):
#     #create a table with every athlete's name, weight, session, and stage and their monthly payment and their total payment and at the end calculate the total the gym should expect

# #def draw_stack_of_triangles(n):
#     #draw a stack of triangles with the given number of triangles, idk why this is in the task.

# print(filter_athletes)

import os


fees = {
    "beginner": 25,
    "intermediate": 30,
    "elite": 35
}


class Athlete:
    def __init__(self, name, weight, sessions, training_plan):
        self.name = name
        self.weight = int(weight)
        self.sessions = int(sessions)
        self.training_plan = training_plan.lower()


def io_ld_athletes(path):
    athletes = []

    with open(path, "r") as file:
        for line in file:
            parts = line.strip().split(",")

            if len(parts) == 4:
                athlete = Athlete(
                    parts[0].strip(),
                    parts[1].strip(),
                    parts[2].strip(),
                    parts[3].strip()
                )
                athletes.append(athlete)

    return tuple(athletes)


def heaviest_athlete(aa):
    heaviest = None

    for athlete in aa:
        if heaviest is None or athlete.weight > heaviest.weight:
            heaviest = athlete

    return heaviest


def io_audit(aa):
    total = 0

    print()
    print(
        f"{'Name':<20} "
        f"{'Weight':<8} "
        f"{'Sessions':<10} "
        f"{'Training':<15} "
        f"{'Fee':<8} "
        f"{'Amount due'}"
    )
    print("-" * 80)

    for athlete in aa:
        fee = fees[athlete.training_plan]
        amount_due = athlete.sessions * fee
        total = total + amount_due

        print(
            f"{athlete.name:<20} "
            f"{athlete.weight:<8} "
            f"{athlete.sessions:<10} "
            f"{athlete.training_plan:<15} "
            f"{fee:<8} "
            f"{amount_due}"
        )

    print("-" * 80)
    print(f"Total audit: {total}")


def find_athlete(aa, name):
    found_athlete = None

    for athlete in aa:
        if athlete.name.lower() == name.lower():
            found_athlete = athlete

    return found_athlete


def fltr_athletes(aa, trn_plan, sessions):
    matching_athletes = []

    for athlete in aa:
        correct_plan = athlete.training_plan == trn_plan.lower()
        enough_sessions = athlete.sessions >= sessions

        if correct_plan and enough_sessions:
            matching_athletes.append(athlete)

    return tuple(matching_athletes)


def athletes_by_trn_pln(aa):
    result = {
        "beginner": 0,
        "intermediate": 0,
        "elite": 0
    }

    for athlete in aa:
        if athlete.training_plan in result:
            result[athlete.training_plan] = (
                result[athlete.training_plan] + 1
            )

    return result


def io_dump_into_txt(path, aa, no_sessions):
    with open(path, "w") as file:
        for athlete in aa:
            if athlete.sessions > no_sessions:
                file.write(
                    f"Name: {athlete.name} "
                    f"Weight: {athlete.weight} "
                    f"Sessions:{athlete.sessions}\n"
                )


def io_draw_stack(N):
    if N > 0 and N % 2 == 1:
        width = 1

        while width <= N:
            print("*" * width)
            width = width + 2
    else:
        print("The stack size must be a positive odd number.")


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def wait_for_user():
    input("\nPress Enter to continue...")


def display_athlete(athlete):
    if athlete is None:
        print("Athlete not found.")
    else:
        print(f"Name: {athlete.name}")
        print(f"Weight: {athlete.weight} kg")
        print(f"Sessions: {athlete.sessions}")
        print(f"Training plan: {athlete.training_plan}")


def display_athletes(aa):
    if len(aa) == 0:
        print("No athletes found.")
    else:
        for athlete in aa:
            display_athlete(athlete)
            print()


def menu():
    print("GYM MANAGER")
    print("=" * 30)
    print("1. Display all athletes")
    print("2. Display the heaviest athlete")
    print("3. Find an athlete")
    print("4. Filter athletes")
    print("5. Count athletes by training plan")
    print("6. Display monthly audit")
    print("7. Export athletes")
    print("8. Draw weight stack")
    print("0. Exit")
    print("=" * 30)


def run_menu(athletes):
    running = True

    while running:
        clear_screen()
        menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            clear_screen()
            display_athletes(athletes)
            wait_for_user()

        elif choice == "2":
            clear_screen()
            athlete = heaviest_athlete(athletes)

            if athlete is None:
                print("There are no athletes.")
            else:
                print("Heaviest athlete:")
                display_athlete(athlete)

            wait_for_user()

        elif choice == "3":
            clear_screen()
            name = input("Enter the athlete's name: ")
            athlete = find_athlete(athletes, name)
            display_athlete(athlete)
            wait_for_user()

        elif choice == "4":
            clear_screen()
            training_plan = input(
                "Enter the training plan: "
            ).strip().lower()

            sessions_text = input(
                "Enter the minimum number of sessions: "
            ).strip()

            if sessions_text.isdigit():
                sessions = int(sessions_text)

                filtered = fltr_athletes(
                    athletes,
                    training_plan,
                    sessions
                )

                display_athletes(filtered)
            else:
                print("Sessions must be a whole number.")

            wait_for_user()

        elif choice == "5":
            clear_screen()
            counts = athletes_by_trn_pln(athletes)

            for training_plan in counts:
                print(f"{training_plan}: {counts[training_plan]}")

            wait_for_user()

        elif choice == "6":
            clear_screen()
            io_audit(athletes)
            wait_for_user()

        elif choice == "7":
            clear_screen()
            output_path = input(
                "Enter the output file path: "
            ).strip()

            sessions_text = input(
                "Export athletes attending more than how many sessions? "
            ).strip()

            if sessions_text.isdigit():
                io_dump_into_txt(
                    output_path,
                    athletes,
                    int(sessions_text)
                )
                print("Athletes exported successfully.")
            else:
                print("Sessions must be a whole number.")

            wait_for_user()

        elif choice == "8":
            clear_screen()
            stack_size = input(
                "Enter an odd stack size: "
            ).strip()

            if stack_size.isdigit():
                io_draw_stack(int(stack_size))
            else:
                print("The stack size must be a whole number.")

            wait_for_user()

        elif choice == "0":
            running = False

        else:
            clear_screen()
            print("Invalid menu option.")
            wait_for_user()


def main():
    data_path = input(
        "Enter the path of the athletes file "
        "(press Enter for athletes.txt): "
    ).strip()

    if data_path == "":
        data_path = "athletes.txt"

    athletes = io_ld_athletes(data_path)
    run_menu(athletes)


if __name__ == "__main__":
    main()