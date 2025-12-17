#Использованные модули
import winsound

#Ядро всей программы
class Core:
    
    #Объявление программы
    def __init__(self):
        self.chapter = 1
        self.items = []
        self.game_over = False
        winsound.PlaySound(None, 0)
        winsound.PlaySound("assets/audiofiles/game.wav", winsound.SND_LOOP + winsound.SND_ASYNC)

    #Функция перезапуска
    def reset_game(self):
        self.chapter = 1
        self.items = []
        self.game_over = False
        winsound.PlaySound(None, 0)
        winsound.PlaySound("assets/audiofiles/game.wav", winsound.SND_LOOP + winsound.SND_ASYNC)
    
    def add_item(self, item_name): #Функция добавления предмета в инвентарь
        if item_name not in self.items:
            self.items.append(item_name)
    
    def remove_item(self, item_name): #Функция удаления предмета из инвентаря
        if item_name in self.items:
            self.items.remove(item_name)
    
    def get_items_text(self): #Функция отображения содержимого инвентаря
        if not self.items:
            return "none"
        return ", ".join(self.items)
    
    def get_chapter_info(self): #Здесь хранится весь текст
        info = {
            "text": "",
            "btn1": "",
            "btn2": "",
            "goto1": 0,
            "goto2": 0,
            "one_btn": False
        }
        
        if self.chapter == 1: #Начало
            info["text"] = "You find yourself in a dark castle."
            info["text"] += "\nYou hear someone's footsteps."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Exit the cell" #(влечёт к стандартному пути и пути без ключей)
            info["btn2"] = "Remain in the cell" #(влечёт к пути униформы)
            info["goto1"] = 2
            info["goto2"] = 10
            self.add_item("shiv")
        
        elif self.chapter == 2: #(стандартный путь)
            info["text"] = "Running out of the cell, you see a soldier."
            info["text"] += "\nHe had a beige uniform with black boots,"
            info["text"] += "\nA steel helmet on his head and a P38 in a holster on his belt."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Attack" #(позволяет продолжить прохождение)
            info["btn2"] = "Don't attack" #(влечёт к смерти)
            info["goto1"] = 3
            info["goto2"] = 88
        
        elif self.chapter == 3: #(стандартный путь)
            info["text"] = "Having stabbed the soldier in the neck, he released a fountain of blood."
            info["text"] += "\nAs he fell dead, he dropped his pistol from its holster."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Take P38" #(позволяет продолжить прохождение)
            info["btn2"] = "Go away" #(влечёт к смерти, но не сразу)
            info["goto1"] = 4
            info["goto2"] = 45
        
        elif self.chapter == 4: #(стандартный путь)
            info["text"] = "You heard someone coming your way. It was a guard with an MP40."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Use P38"#(позволяет продолжить прохождение)
            info["btn2"] = "Use shiv" #(влечёт к смерти)
            info["goto1"] = 5
            info["goto2"] = 88
            self.remove_item("shiv")
            self.add_item("Walther P38")
        
        elif self.chapter == 5: #(стандартный путь)
            info["text"] = "After shooting him, you took the submachine gun from him."
            info["text"] += "\nYou heard voices and many footsteps outside the door."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Use P38" #(влечёт к смерти)
            info["btn2"] = "Use MP40" #(позволяет продолжить прохождение)
            info["goto1"] = 88
            info["goto2"] = 6
            self.add_item("MP40")
        
        elif self.chapter == 6: #(стандартный путь)
            info["text"] = "You reacted in time and shot numerous guards."
            info["text"] += "\nAmong the pile of corpses was a key and a knife."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Go away" #(влечёт к пути пути без ключей)
            info["btn2"] = "Take keys and knife." #(позволяет продолжить прохождение)
            info["goto1"] = 75
            info["goto2"] = 7
        
        elif self.chapter == 7: #(стандартный путь)
            info["text"] = "After walking through many corridors, killing every Nazi you meet along the way,"
            info["text"] += "\nlooking at the many swastikas on flags and countless portraits of the Fuhrer, you reach the exit."
            info["text"] += "\nOn your way you see a muscular blond man with a machine gun - a castle guard."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Rush with MP40" #(влечёт к смерти)
            info["btn2"] = "Kill quietly with knife" #(позволяет продолжить прохождение)
            info["goto1"] = 88
            info["goto2"] = 8
            self.add_item("keys")
            self.add_item("knife")
        
        elif self.chapter == 8: #(стандартный путь)
            info["text"] = "You quietly walk around him from behind and slit his throat."
            info["text"] += "\nYou move on. Freedom is near."
            info["btn1"] = "Unlock the door" #(позволяет закончить прохождение)
            info["goto1"] = 90
            info["one_btn"] = True
        
        elif self.chapter == 10: #(путь в униформе)
            info["text"] = "You are standing in a cell."
            info["text"] += "\nThe door opens and a soldier approaches you."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Attack" #(позволяет продолжить прохождение)
            info["btn2"] = "Do nothing" #(влечёт к смерти)
            info["goto1"] = 11
            info["goto2"] = 89
        
        elif self.chapter == 11:
            info["text"] = "Having stabbed the soldier in the neck, he released a fountain of blood."
            info["text"] += "\nAs he fell dead, he dropped his pistol from its holster."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Take P38" #(влечёт к смерти, но не сразу)
            info["btn2"] = "Wear his uniform" #(позволяет продолжить прохождение)
            info["goto1"] = 12
            info["goto2"] = 20
            self.remove_item("shiv")
        
        elif self.chapter == 12: #(путь в униформе)
            info["text"] = "As you exit the cell, you see a horde of guards,"
            info["text"] += "\nall armed with rifles, submachine guns, and more."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Go out to them" #(влечёт к смерти)
            info["goto1"] = 88
            info["one_btn"] = True
            self.add_item("Walther P38")
        
        elif self.chapter == 20: #(путь в униформе)
            info["text"] = "You're lucky to be blond and blue-eyed."
            info["text"] += "\nWearing the uniform, you'll blend in perfectly."
            info["btn1"] = "Exit the cell" #(позволяет продолжить прохождение)
            info["goto1"] = 21
            info["one_btn"] = True
            self.add_item("uniform")
            self.add_item("papers")
            self.add_item("keys")
        
        elif self.chapter == 21: #(путь в униформе)
            info["text"] = "After passing through corridors hung with swastika flags, portraits of Hitler,"
            info["text"] += "\nand other such things, you reach the exit."
            info["text"] += "\nThere stands a muscular blond man with a machine gun—the castle guard."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Present papers" #(влечёт к смерти)
            info["btn2"] = "Leave quietly" #(позволяет продолжить прохождение)
            info["goto1"] = 22
            info["goto2"] = 30
        
        elif self.chapter == 30:  #(путь в униформе)
            info["text"] = "And they quietly walked past the guard."
            info["text"] += "\nIt was lucky he was distracted and didn't notice you."
            info["btn1"] = "Open the door" #(позволяет закончить прохождение)
            info["goto1"] = 90
            info["one_btn"] = True
        
        elif self.chapter == 45: #(безвыходная ситуация)
            info["text"] = "You saw guard with an MP40."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Attack him" #(влечёт к смерти)
            info["btn2"] = "Run away" #(влечёт к смерти)
            info["goto1"] = 88
            info["goto2"] = 88
        
        elif self.chapter == 75: #(путь без ключей)
            info["text"] = "After walking through many corridors, killing every Nazi you meet along the way,"
            info["text"] += "\nlooking at the many swastikas on flags and countless portraits of the Fuhrer, you reach the exit."
            info["text"] += "\nOn your way you see a muscular blond man with a machine gun - a castle guard."
            info["text"] += "\nWhat are you going to do?"
            info["btn1"] = "Use MP40" #(влечёт к смерти)
            info["btn2"] = "Use P38" #(позволяет продолжить прохождение)
            info["goto1"] = 88
            info["goto2"] = 85
        
        elif self.chapter == 85: #(путь без ключей)
            info["text"] = "After eliminating the guard with a precise shot to the head from the P38,"
            info["text"] += "\nyou approach the exit and find it locked."
            info["btn1"] = "Use P38" #(позволяет продолжить прохождение)
            info["btn2"] = "Use MP40" #(позволяет продолжить прохождение)
            info["goto1"] = 86
            info["goto2"] = 87

        elif self.chapter == 86: #(путь без ключей)
            info["text"] = "The bullet bounced off the lock. You sighed in great disappointment."
            info["btn1"] = "Next" #(позволяет закончить прохождение грандиозной неудачей)
            info["goto1"] = 91
            info["one_btn"] = True

        elif self.chapter == 87: #(путь без ключей)
            info["text"] = "The lock was only slightly dented. You sighed in great disappointment."
            info["btn1"] = "Next" #(позволяет закончить прохождение грандиозной неудачей)
            info["goto1"] = 91
            info["one_btn"] = True

        elif self.chapter == 88: #Проигрыш (стандартный)
            info["text"] = "You have been shot. GAME OVER."
            self.game_over = True
            winsound.PlaySound(None, 0)
            winsound.PlaySound("assets/audiofiles/lose.wav", winsound.SND_LOOP + winsound.SND_ASYNC)

        elif self.chapter == 89: #Проигрыш (путь в униформе)
            info["text"] = "You have been beaten to death. GAME OVER."
            self.game_over = True
            winsound.PlaySound(None, 0)
            winsound.PlaySound("assets/audiofiles/lose.wav", winsound.SND_LOOP + winsound.SND_ASYNC)
        
        elif self.chapter == 91: #Проигрыш (путь без ключей)
            info["text"] = "You were unable to escape from the castle. GAME OVER."
            self.game_over = True
            winsound.PlaySound(None, 0)
            winsound.PlaySound("assets/audiofiles/lose.wav", winsound.SND_LOOP + winsound.SND_ASYNC)

        elif self.chapter == 22: #Проигрыш (путь в униформе)
            info["text"] = "After looking at the documents, he glanced at you."
            info["text"] += "\nIn the photo, you look completely different than you actually are. GAME OVER."
            self.game_over = True
            winsound.PlaySound(None, 0)
            winsound.PlaySound("assets/audiofiles/lose.wav", winsound.SND_LOOP + winsound.SND_ASYNC)

        elif self.chapter == 90: #Победа (в независимости от того по какому пути ты пошёл)
            info["text"] = "YEAH! You have successfully escaped from prison. Congratulations!"
            self.game_over = True
            winsound.PlaySound(None, 0)
            winsound.PlaySound("assets/audiofiles/win.wav", winsound.SND_LOOP + winsound.SND_ASYNC)
            self.remove_item("keys")
        
        return info
    
    def go_to_chapter(self, next_chap):
        self.chapter = next_chap
        return self.get_chapter_info()