#########################################################
# COMP1811 CW1:
#  1st member : Oscar Dziarnowski Piwowar   001530157
#  2nd member : Shane William Cambridge     001554434
#  
#  LAB        : Mon 12:00-14:00 KW015   
##########################################################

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
                athletes.append(Athlete(
                    parts[0].strip(),
                    parts[1].strip(),
                    parts[2].strip(),
                    parts[3].strip()
                ))

    return tuple(athletes)


def heaviest_athlete(aa):
    heaviest = None

    for athlete in aa:
        if heaviest is None or athlete.weight > heaviest.weight:
            heaviest = athlete

    return heaviest


def io_audit(aa):
    total = 0

    print("Name | weight | session | training | fee | Amount due")

    for athlete in aa:
        fee = fees[athlete.training_plan]
        amount_due = athlete.sessions * fee
        total = total + amount_due

        print(f"{athlete.name} | {athlete.weight} | {athlete.sessions} | "
              f"{athlete.training_plan} | {fee} | {amount_due}")

    print(f"Total audit: {total}")


def find_athlete(aa, name):
    found = None
    i = 0

    while i < len(aa) and found is None:
        if aa[i].name.lower() == name.lower():
            found = aa[i]
        i = i + 1

    return found


def fltr_athletes(aa, trn_plan, sessions):
    result = []

    for athlete in aa:
        if athlete.training_plan == trn_plan.lower() and athlete.sessions >= sessions:
            result.append(athlete)

    return tuple(result)


def athletes_by_trn_pln(aa) -> dict:
    table = {"beginner": 0, "intermediate": 0, "elite": 0}

    for athlete in aa:
        if athlete.training_plan in table:
            table[athlete.training_plan] = table[athlete.training_plan] + 1

    return table


def io_dump_into_txt(path: str, aa: tuple, no_sessions):
    result = []

    for athlete in aa:
        if athlete.sessions > no_sessions:
            result.append(athlete)

    with open(path, "w") as file:
        for athlete in result:
            file.write(f"Name: {athlete.name} "
                       f"Weight: {athlete.weight} "
                       f"Sessions:{athlete.sessions}\n")

    return (len(result), len(aa))


def io_draw_stack(N):
    width = 1

    while width <= N:
        spaces = (N - width) // 2
        print(" " * spaces + "*" * width)
        width = width + 2



def show_athlete(a):
    print(f"Name: {a.name}  Weight: {a.weight}  "
          f"Sessions: {a.sessions}  Plan: {a.training_plan}")


def menu(path):
    athletes = io_ld_athletes(path)
    running = True

    while running:
        print()
        print("GYM MANAGER")
        print("1 - Show all athletes")
        print("2 - Heaviest athlete")
        print("3 - Find athlete by name")
        print("4 - Filter by plan and minimum sessions")
        print("5 - Count athletes by plan")
        print("6 - Audit")
        print("7 - Export athletes to file")
        print("8 - Draw stack")
        print("0 - Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            for a in athletes:
                show_athlete(a)

        elif choice == "2":
            a = heaviest_athlete(athletes)
            if a is None:
                print("There are no athletes.")
            else:
                show_athlete(a)

        elif choice == "3":
            a = find_athlete(athletes, input("Name: ").strip())
            if a is None:
                print("Athlete not found.")
            else:
                show_athlete(a)

        elif choice == "4":
            plan = input("Training plan: ").strip()
            minimum = input("Minimum sessions: ").strip()
            if minimum.isdigit():
                found = fltr_athletes(athletes, plan, int(minimum))
                if len(found) == 0:
                    print("No athletes found.")
                for a in found:
                    show_athlete(a)
            else:
                print("Sessions must be a whole number.")

        elif choice == "5":
            counts = athletes_by_trn_pln(athletes)
            for plan in counts:
                print(f"{plan}: {counts[plan]}")

        elif choice == "6":
            io_audit(athletes)

        elif choice == "7":
            out_path = input("Output file path: ").strip()
            minimum = input("Export athletes with more than how many sessions? ").strip()
            if minimum.isdigit():
                saved, total = io_dump_into_txt(out_path, athletes, int(minimum))
                print(f"Saved {saved} of {total} athletes.")
            else:
                print("Sessions must be a whole number.")

        elif choice == "8":
            n = input("Odd number of weights: ").strip()
            if n.isdigit() and int(n) % 2 == 1:
                io_draw_stack(int(n))
            else:
                print("Please enter a positive odd number.")

        elif choice == "0":
            running = False

        else:
            print("Invalid option.")

menu("athletes.txt")
