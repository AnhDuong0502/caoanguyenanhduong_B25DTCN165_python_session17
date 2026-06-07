
import itertools

teams_list = []
match_schedule = []


def input_teams():
    teams = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    clean_teams = [
        team.strip().upper()
        for team in teams.split(",")
        if team.strip()
    ]

    unique_teams = []

    for team in clean_teams:
        if team not in unique_teams:
            unique_teams.append(team)

    return unique_teams


def create_schedule(teams):
    matches = itertools.combinations(teams, 2)

    return [
        f"{team_a} vs {team_b}"
        for team_a, team_b in matches
    ]


def generate_match_ids(schedule):
    match_ids = []

    for index, match in enumerate(schedule, start=1):
        team_a, team_b = match.split(" vs ")

        code_a = f"{team_a[:3]:X<3}"
        code_b = f"{team_b[:3]:X<3}"

        match_id = f"M{index:02d}-{code_a}-{code_b}"

        match_ids.append((match, match_id))

    return match_ids

if __name__ == "__main__":
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động")
        print("4. Đóng hệ thống")
        print("==============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NHẬP DANH SÁCH ---")

            teams_list = input_teams()

            print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

        elif choice == "2":
            if len(teams_list) < 2:
                print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
                continue

            match_schedule = create_schedule(teams_list)

            print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

            for index, match in enumerate(match_schedule, start=1):
                print(f"{index}. {match}")

            print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

        elif choice == "3":
            if not match_schedule:
                print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
                continue

            print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

            match_ids = generate_match_ids(match_schedule)

            for index, (match, match_id) in enumerate(match_ids, start=1):
                print(f"Trận {index} ({match}) -> ID: {match_id}")

        elif choice == "4":
            print("Đóng hệ thống...")
            break

        else:
            print("Lựa chọn không hợp lệ.")

