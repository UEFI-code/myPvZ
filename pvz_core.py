import threading
import time

zombies = []
peashooters = []
peas = []
border_max = 200

# screen left = 200, screen right = 0
# when zombie.position goes beyond 200, it means the zombie has eaten your brain

class Zombie:
    def __init__(self):
        self.hp = 100
        self.position = 0
        self.status = 0 # 0: moving, 1: attacking
    
    def run(self):
        print("🧟 Zombie thread started! Initial HP: 100")
        while self.hp > 0:
            # scan for nearest peashooter
            peashooter = None; last_peashooter_pos = 201
            for p in peashooters:
                if p.hp > 0 and p.position >= self.position and p.position < last_peashooter_pos:
                    peashooter = p
                    last_peashooter_pos = p.position
            if peashooter is None or self.position < peashooter.position:
                self.status = 0
                self.position += 20
                if self.position >= border_max:
                    print("🧟 The zombie ate your brain!")
                    break
            else:
                print(f"🧟 Zombie contacted peashooter at {peashooter.position},{self.position}!")
                self.status = 1
                peashooter.hp -= 20
                print(f"🧟 Peashooter took 20 damage! Remaining HP: {peashooter.hp}")
            time.sleep(1)
        print("🧟 Zombie thread exiting!")
        for i in range(len(zombies)):
            if zombies[i] == self:
                del zombies[i]
                break

class Peashooter:
    def __init__(self):
        self.hp = 100
        self.position = 100
        self.status = 0 # 0: idle, 1: shooting
    
    def run(self):
        print("🌱 Peashooter thread started! Initial HP: 100")
        pea_counter = 0
        while self.hp > 0:
            # scan for nearest zombie
            zombie = None; last_zombie_pos = -1
            for z in zombies:
                if z.hp > 0 and z.position <= self.position and z.position > last_zombie_pos:
                    zombie = z
                    last_zombie_pos = z.position
            if zombie is None:
                self.status = 0
                time.sleep(1)
                continue
            self.status = 1
            pea_counter += 1
            pea = Pea(pea_counter, self.position)
            peas.append(pea)
            print(f"🌱 Fired pea {pea_counter}!")
            threading.Thread(target=pea.run, name=f"Pea-{pea_counter}", daemon=True).start()
            time.sleep(2)
        
        print("🌱 Peashooter was eaten!")
        for i in range(len(peashooters)):
            if peashooters[i] == self:
                del peashooters[i]
                break

class Pea:
    def __init__(self, pea_id, position):
        self.position = position
        self.pea_id = pea_id
    
    def run(self):
        while self.position > 0:
            # scan for nearest zombie
            zombie = None; last_zombie_pos = -1
            for z in zombies:
                if z.hp > 0 and z.position <= self.position and z.position > last_zombie_pos:
                    zombie = z
                    last_zombie_pos = z.position
            self.position -= 5
            if zombie and abs(self.position - zombie.position) <= 5:
                print(f"🟢 Pea {self.pea_id} hit the zombie! Position: {self.position}")
                zombie.hp -= 20
                print(f"💥 Zombie took 20 damage! Remaining HP: {zombie.hp}")
                return
            time.sleep(0.1)
        print(f"🟢 Pea {self.pea_id} thread exiting")
        for i in range(len(peas)):
            if peas[i] == self:
                del peas[i]
                break

def main():
    print("🎮 Plants vs. Zombies Demo started!")
    print("Game rules:")
    print("- Zombie initial HP: 100, Peashooter initial HP: 100")
    print("- Peas deal 20 damage when they hit zombies")
    print("- Zombies deal 20 damage per second when touching a Peashooter")
    print("-" * 50)
    
    zombies.append(Zombie())
    peashooters.append(Peashooter())

    for zombie in zombies:
        zombie_thread = threading.Thread(target=zombie.run, name="Zombie")
        zombie_thread.start()

    for peashooter in peashooters:
        peashooter_thread = threading.Thread(target=peashooter.run, name="Peashooter")
        peashooter_thread.start()
    
    print("🎮 Main thread waiting for all character threads to exit...")

    # in case that peashooter beat all zombies but peashooter is still alive
    while len(zombies) > 0 :
        time.sleep(1)

    if len(peashooters) > 0:
        print("Force exit: Peashooter is still alive but all zombies are dead")
        for peashooter in peashooters:
            peashooter.hp = 0

if __name__ == "__main__":
    main()