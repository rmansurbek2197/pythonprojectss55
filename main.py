class WindSpeedAnalyzer:
    def __init__(self, wind_speeds):
        self.wind_speeds = wind_speeds

    def calculate_average_wind_speed(self):
        return sum(self.wind_speeds) / len(self.wind_speeds)

    def calculate_max_wind_speed(self):
        return max(self.wind_speeds)

    def calculate_min_wind_speed(self):
        return min(self.wind_speeds)

    def analyze_wind_speed(self):
        average = self.calculate_average_wind_speed()
        max_speed = self.calculate_max_wind_speed()
        min_speed = self.calculate_min_wind_speed()
        print(f"O'rtacha shamol tezligi: {average} m/s")
        print(f"Eng yuqori shamol tezligi: {max_speed} m/s")
        print(f"Eng past shamol tezligi: {min_speed} m/s")

class WeatherStation:
    def __init__(self):
        self.wind_speeds = []

    def add_wind_speed(self, speed):
        self.wind_speeds.append(speed)

    def analyze_wind_speeds(self):
        analyzer = WindSpeedAnalyzer(self.wind_speeds)
        analyzer.analyze_wind_speed()

def main():
    station = WeatherStation()
    while True:
        print("1. Shamol tezligini qo'shish")
        print("2. Shamol tezligini analiz qilish")
        print("3. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            speed = float(input("Shamol tezligini kiriting (m/s): "))
            station.add_wind_speed(speed)
        elif choice == "2":
            if station.wind_speeds:
                station.analyze_wind_speeds()
            else:
                print("Hech qanday shamol tezligi ma'lumoti yo'q")
        elif choice == "3":
            break
        else:
            print("Noto'g'ri tanlov")

if __name__ == "__main__":
    main()