import pyxel
import time
import random

# 画面サイズ
W = 240
H = 160
CELL = 8  # 1マスの大きさ（8x8）

score=0



# グリッドのマス数
GRID_W = W // CELL  # 20
GRID_H = H // CELL  # 15


# スネークの初期状態（画面中央付近からスタート）
snake = [(15, 9), (14, 9), (13, 9)]  # (x, y) のタプルのリスト
dx = 1  # 移動方向（x）
dy = 0  # 移動方向（y）

# 2匹目（赤・中央付近から反対方向へスタート）
snake2 = [(14, 10), (15, 10), (16, 10)]
dx2, dy2 = -1, 0

# エサ
food = (5, 5)

# ゲーム状態
game_over = False

# 移動のスピード調整用
last_move_time = time.time()


def place_food():
    """スネークの体と重ならないランダムな位置にエサを置く"""
    global food
    while True:
        x = random.randrange(GRID_W)
        y = random.randrange(GRID_H)
        if (x, y) not in snake and (x, y) not in snake2:
            food = (x, y)
            break


def update():
    global dx, dy, dx2, dy2, last_move_time, game_over,score

    if game_over:
        return

    # 方向転換（逆走は不可にしている）
    if pyxel.btnp(pyxel.KEY_LEFT) and dx != 1:
        dx, dy = -1, 0
        dx2, dy2 = 1, 0
    if pyxel.btnp(pyxel.KEY_RIGHT) and dx != -1:
        dx, dy = 1, 0
        dx2, dy2 = -1, 0
    if pyxel.btnp(pyxel.KEY_UP) and dy != 1:
        dx, dy = 0, -1
        dx2, dy2 = 0, 1
    if pyxel.btnp(pyxel.KEY_DOWN) and dy != -1:
        dx, dy = 0, 1
        dx2, dy2 = 0, -1

    now = time.time()

    # 0.2秒毎に1マス進む
    if now - last_move_time < 0.2:
        return

    last_move_time = now

    # 新しい頭の位置
    head_x, head_y = snake[0]
    new_x = head_x + dx
    new_y = head_y + dy

    head_x2, head_y2 = snake2[0]
    new_x2 = head_x2 + dx2
    new_y2 = head_y2 + dy2

    # 壁にぶつかったらゲームオーバー
    if new_x < 0 or new_x >= GRID_W or new_y < 0 or new_y >= GRID_H:
        game_over = True
        return
    if new_x2 < 0 or new_x2 >= GRID_W or new_y2 < 0 or new_y2 >= GRID_H:
        game_over = True
        return
    if (new_x2, new_y2) in snake or (new_x2, new_y2) in snake2:
        game_over = True
        return

    # 自分の体や相手の体にぶつかったらゲームオーバー
    if (new_x, new_y) in snake or (new_x, new_y) in snake2:
        game_over = True
        return

    # 1匹目：頭を先頭に追加
    snake.insert(0, (new_x, new_y))

    # 1匹目：エサを食べたかどうか
    if (new_x, new_y) == food:
        # 体を伸ばす
        place_food()
        score+=10
    else:
        # 何も食べていないので、しっぽを削除して長さを保つ
        snake.pop()

    # 2匹目：頭を先頭に追加
    snake2.insert(0, (new_x2, new_y2))

    # 2匹目：エサを食べたかどうか
    if (new_x2, new_y2) == food:
        # 体を伸ばす
        place_food()
        score+=10
    else:
        # 何も食べていないので、しっぽを削除して長さを保つ
        snake2.pop()


def draw():
    pyxel.cls(0)

    # エサの描画
    fx, fy = food
    pyxel.rect(fx * CELL, fy * CELL, CELL, CELL, 8)

    # スネークの描画
    for i, (x, y) in enumerate(snake):
        color = 11 if i == 0 else 7  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)

    # 2匹目（赤）の描画
    for i, (x, y) in enumerate(snake2):
        color = 8 if i == 0 else 14  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)

    # ゲームオーバー表示（W=240, H=160 の中央付近）
    if game_over:
        pyxel.text(102, 72, "GAME OVER", 8)

    pyxel.text(0,0,f"SCORE:{score}",1)


# ゲーム開始
pyxel.init(W, H, title="Snake Sample")


pyxel.run(update, draw)