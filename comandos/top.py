import vlc
import time
import os


def top_player():
    arquivo = r"D:\Desktop\Mallow-Bot-main\musicas\drumshow.mp3"

    player = vlc.MediaPlayer(arquivo)

    player.play()


if __name__ == "__main__":
    top_player()