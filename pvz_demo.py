import threading
import time

zombie = None
peashooter = None

class Zombie:
    """僵尸类"""
    def __init__(self):
        self.hp = 100
        self.position = 0
    
    def run(self):
        """僵尸线程主函数"""
        print("🧟 僵尸线程启动！初始HP: 100")
        
        while self.hp > 0:
            # 移动
            if self.position < 100:
                self.position += 1
                
            # 检查是否接触豌豆射手
            if self.position >= 100 and peashooter and peashooter.hp > 0:
                print("🧟 僵尸接触到豌豆射手，开始攻击！")
                peashooter.hp -= 20
                print(f"🌱 豌豆射手受到20伤害！剩余HP: {peashooter.hp}")
                if peashooter.hp <= 0:
                    print("💀 豌豆射手被吃掉了！")
            
            time.sleep(1)  # 每秒移动/攻击
        
        print("🧟 僵尸线程退出！")

class Peashooter:
    """豌豆射手类"""
    def __init__(self):
        self.hp = 100
        self.position = 100
    
    def run(self):
        """豌豆射手线程主函数"""
        print("🌱 豌豆射手线程启动！初始HP: 100")
        pea_counter = 0
        
        while self.hp > 0 and (zombie is None or zombie.hp > 0):
            # 发射豌豆
            pea_counter += 1
            pea = Pea(pea_counter)
            
            print(f"🌱 豌豆射手发射豌豆{pea_counter}！")
            
            # 创建豌豆线程
            pea_thread = threading.Thread(target=pea.run, name=f"Pea-{pea_counter}")
            pea_thread.daemon = True
            pea_thread.start()
            
            time.sleep(2)  # 每2秒发射一次
        
        if self.hp <= 0:
            print("🌱 豌豆射手被吃掉，线程退出！")
        elif zombie and zombie.hp <= 0:
            print("🌱 僵尸已死，豌豆射手停止射击，线程退出！")
        else:
            print("🌱 豌豆射手线程退出！")

class Pea:
    """豌豆类"""
    def __init__(self, pea_id):
        self.position = 100  # 从豌豆射手位置发射
        self.pea_id = pea_id
    
    def run(self):
        """豌豆线程主函数"""
        while self.position > 0:
            # 向左移动
            self.position -= 5
            
            # 检查是否击中僵尸
            if zombie and abs(self.position - zombie.position) <= 5:
                print(f"🟢 豌豆{self.pea_id} 击中僵尸！位置: {self.position}")
                zombie.hp -= 20
                print(f"💥 僵尸受到20伤害！剩余HP: {zombie.hp}")
                if zombie.hp <= 0:
                    print("僵尸被击败了！")
                # 豌豆击中后退出
                break
            
            time.sleep(0.1)  # 豌豆移动速度

        print(f"🟢 豌豆{self.pea_id} 线程退出")

def main():
    """主函数（主线程）"""
    global zombie, peashooter
    
    print("🎮 植物大战僵尸 Demo 开始！")
    print("游戏规则：")
    print("- 僵尸初始HP: 100，豌豆射手初始HP: 100")
    print("- 豌豆击中僵尸造成20伤害")
    print("- 僵尸接触豌豆射手时每秒造成20伤害")
    print("- 主线程等待所有角色线程退出")
    print("-" * 50)
    
    # 创建角色对象
    zombie = Zombie()
    peashooter = Peashooter()
    
    # 创建并启动线程
    zombie_thread = threading.Thread(target=zombie.run, name="Zombie")
    peashooter_thread = threading.Thread(target=peashooter.run, name="Peashooter")
    
    zombie_thread.start()
    peashooter_thread.start()
    
    print("🎮 主线程等待所有角色线程退出...")
    
    # 主线程等待所有线程退出（干等着）
    zombie_thread.join()
    peashooter_thread.join()
    
    print("🎮 所有线程已退出，游戏结束！")

if __name__ == "__main__":
    main()