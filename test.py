import pygetwindow as gw
import pyautogui
from PIL import Image
import time
def find_window(title):
    # 获取窗口
    windows = gw.getWindowsWithTitle(title)
    if windows:
        return windows[0]
    else:
        return None

def autoclick():
    # 识别当前窗口的图像
    # print(f"窗口位置: ({win.left}, {win.top}), 大小: ({win.width}x{win.height})")
    screenshot = pyautogui.screenshot(region=(win.left, win.top, win.width, win.height))
    # screenshot.save('debug_screenshot.png')
    # print('已保存当前窗口截图为 debug_screenshot.png')
    start = Image.open('start.png')
    init = Image.open('init3.png')
    select = Image.open('select.png')
    random = Image.open('random2.png')
    end = Image.open('end3.png')
    # 在截图中查找模板图像
    try:
        StartButton = pyautogui.locate(start, screenshot,confidence=0.6)
        print(f"StartButton: {StartButton}")
    except Exception as e:
        StartButton = None
    try:
        InitButton = pyautogui.locate(init, screenshot)
        print(f"InitButton: {InitButton}")
    except Exception as e:
        InitButton = None   
    try:
        EndButton = pyautogui.locate(end, screenshot)
    except Exception as e:
        EndButton = None
    try:
        SelectButton = pyautogui.locate(select, screenshot,confidence=0.6)
        print(f"SelectButton: {SelectButton}")
    except Exception as e:
        SelectButton = None
    try:
        RandomButton = pyautogui.locate(random, screenshot)
        print(f"RandomButton: {RandomButton}")
    except Exception as e:
        RandomButton = None
    # 如果找到按钮，点击
    if StartButton:
        print('找到开始按钮，点击')
        x, y = pyautogui.center(StartButton)
        pyautogui.click(x + win.left, y + win.top)
    elif InitButton:
        print('找到初始化按钮，点击')
        x, y = pyautogui.center(InitButton)
        time.sleep(1)
        pyautogui.click(x + win.left, y  + win.top)
    elif EndButton:
        print('找到结束按钮，点击')
        x, y = pyautogui.center(EndButton)
        pyautogui.click(x + win.left, y + win.top)
    elif SelectButton:
        print('找到选择按钮，点击')
        x, y = pyautogui.center(SelectButton)
        pyautogui.click(x + win.left, y + 100 +  win.top)
    elif RandomButton:
        print('找到随机按钮，点击')
        x, y = pyautogui.center(RandomButton)
        pyautogui.click(x + win.left, y + win.top)
        time.sleep(1)
        pyautogui.click(x + win.left, y - 150 + win.top)
    

if __name__ == '__main__':
     win = find_window('向僵尸开炮')
     if win:
         # 自动恢复并激活窗口
         if win.isMinimized:
             win.restore()
         win.activate()
         time.sleep(0.5)  # 等待窗口激活
         while win:
             autoclick()
             time.sleep(2)  # 每2秒检查一次