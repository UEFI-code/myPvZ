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
        print("🧟 僵尸线程启动！初始HP: 100")
        while self.hp > 0:
            if self.position < peashooter.position or peashooter.hp <= 0:
                self.position += 20
            else:
                print("🧟 僵尸接触到豌豆射手，开始攻击！")
                peashooter.hp -= 20
                print(f"🧟 豌豆射手受到20伤害！剩余HP: {peashooter.hp}")
                if peashooter.hp <= 0:
                    print("💀 豌豆射手被吃掉了！")
            if self.position >= border_max:
                print("🧟 僵尸吃掉了你的脑子！")
                break
            time.sleep(1)
        print("🧟 僵尸线程退出！")

class Peashooter:
    def __init__(self):
        self.hp = 100
        self.position = 100
    
    def run(self):
        print("🌱 豌豆射手线程启动！初始HP: 100")
        pea_counter = 0
        while self.hp > 0 and zombie.hp > 0:
            pea_counter += 1
            pea = Pea(pea_counter, self.position)
            print(f"🌱 发射豌豆{pea_counter}！")
            pea_thread = threading.Thread(target=pea.run, name=f"Pea-{pea_counter}", daemon=True)
            pea_thread.start()
            time.sleep(2)
        if self.hp <= 0:
            print("🌱 豌豆射手被吃掉！")
        elif zombie.hp <= 0:
            print("🌱 僵尸已死，豌豆射手停止射击！")

class Pea:
    def __init__(self, pea_id, position):
        self.position = position
        self.pea_id = pea_id
    
    def run(self):
        while self.position > 0:
            self.position -= 5
            if abs(self.position - zombie.position) <= 5:
                print(f"🟢 豌豆{self.pea_id} 击中僵尸！位置: {self.position}")
                zombie.hp -= 20
                print(f"💥 僵尸受到20伤害！剩余HP: {zombie.hp}")
                if zombie.hp <= 0:
                    print("僵尸被击败了！")
                return
            time.sleep(0.1)
        print(f"🟢 豌豆{self.pea_id} 线程退出")

def main():
    global zombie, peashooter
    
    print("🎮 植物大战僵尸 Demo 开始！")
    print("游戏规则：")
    print("- 僵尸初始HP: 100，豌豆射手初始HP: 100")
    print("- 豌豆击中僵尸造成20伤害")
    print("- 僵尸接触豌豆射手时每秒造成20伤害")
    print("- 主线程等待所有角色线程退出")
    print("-" * 50)
    
    zombie = Zombie()
    peashooter = Peashooter()
    
    zombie_thread = threading.Thread(target=zombie.run, name="Zombie")
    peashooter_thread = threading.Thread(target=peashooter.run, name="Peashooter")
    
    zombie_thread.start()
    peashooter_thread.start()
    
    print("🎮 主线程等待所有角色线程退出...")

    zombie_thread.join()
    peashooter_thread.join()
    
    print("🎮 所有线程已退出，游戏结束！")

if __name__ == "__main__":
    main()