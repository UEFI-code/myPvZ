import threading
import time

zombie = None
peashooter = None
border_max = 200

class Zombie:
    def __init__(self):
        self.hp = 100
        self.position = 0
    
    def run(self):
        print("🧟 Zombie thread started! Initial HP: 100")
        while self.hp > 0:
            if self.position < peashooter.position or peashooter.hp <= 0:
                self.position += 20
            else:
                print("🧟 Zombie reached the Peashooter and started attacking!")
                peashooter.hp -= 20
                print(f"🧟 Peashooter took 20 damage! Remaining HP: {peashooter.hp}")
                if peashooter.hp <= 0:
                    print("💀 Peashooter was eaten!")
            if self.position >= border_max:
                print("🧟 The zombie ate your brain!")
                break
            time.sleep(1)
        print("🧟 Zombie thread exiting!")

class Peashooter:
    def __init__(self):
        self.hp = 100
        self.position = 100
    
    def run(self):
        print("🌱 Peashooter thread started! Initial HP: 100")
        pea_counter = 0
        while self.hp > 0 and zombie.hp > 0:
            pea_counter += 1
            pea = Pea(pea_counter, self.position)
            print(f"🌱 Fired pea {pea_counter}!")
            pea_thread = threading.Thread(target=pea.run, name=f"Pea-{pea_counter}", daemon=True)
            pea_thread.start()
            time.sleep(2)
        if self.hp <= 0:
            print("🌱 Peashooter was eaten!")
        elif zombie.hp <= 0:
            print("🌱 Zombie defeated, Peashooter stopped firing!")

class Pea:
    def __init__(self, pea_id, position):
        self.position = position
        self.pea_id = pea_id
    
    def run(self):
        while self.position > 0:
            self.position -= 5
            if abs(self.position - zombie.position) <= 5:
                print(f"🟢 Pea {self.pea_id} hit the zombie! Position: {self.position}")
                zombie.hp -= 20
                print(f"💥 Zombie took 20 damage! Remaining HP: {zombie.hp}")
                if zombie.hp <= 0:
                    print("Zombie was defeated!")
                return
            time.sleep(0.1)
        print(f"🟢 Pea {self.pea_id} thread exiting")

def main():
    global zombie, peashooter
    
    print("🎮 Plants vs. Zombies Demo started!")
    print("Game rules:")
    print("- Zombie initial HP: 100, Peashooter initial HP: 100")
    print("- Peas deal 20 damage when they hit zombies")
    print("- Zombies deal 20 damage per second when touching a Peashooter")
    print("- Main thread waits for all character threads to exit")
    print("-" * 50)
    
    zombie = Zombie()
    peashooter = Peashooter()
    
    zombie_thread = threading.Thread(target=zombie.run, name="Zombie")
    peashooter_thread = threading.Thread(target=peashooter.run, name="Peashooter")
    
    zombie_thread.start()
    peashooter_thread.start()
    
    print("🎮 Main thread waiting for all character threads to exit...")

    zombie_thread.join()
    peashooter_thread.join()
    
    print("🎮 All threads exited. Game over!")

if __name__ == "__main__":
    main()