# 一掬花雨 · 敦煌莫高窟

红衣飞天回首散花，青衣飞天伸手接住一朵。花在指尖旋转，绽成一座藻井。

**[打开互动壁画](https://crazystarxu.github.io/dunhuang-flower-rain/)**　·　[下载 1080p 有声短片](https://github.com/CrazyStarXu/dunhuang-flower-rain/releases/latest/download/dunhuang-flower-rain.mp4)　·　[下载离线互动版](https://github.com/CrazyStarXu/dunhuang-flower-rain/releases/latest/download/dunhuang-flower-rain.html)

[![两身飞天在楼阁上空相逐，一朵花在她们之间绽开](cover.jpg)](https://crazystarxu.github.io/dunhuang-flower-rain/)

## 赏画

- 画面循环 24 秒，点击「听乐」开启配乐。手机横屏观看效果更好。
- 点击画面散花，从左向右轻点能听到由低到高的音。
- 点击「画记」了解灵感来源。也可以用空格键暂停或继续，按 M 切换音乐，按 R 重映。

## 灵感

[敦煌研究院介绍的莫高窟第 320 窟](https://www.dha.ac.cn/info/1425/3599.htm)南壁绘有四身飞天，两两追逐。这次创作取其中一组，将她们和北壁的楼阁莲池、窟顶的团花纹样放在同一幅画里。接花的故事、图案和设色均为当代艺术想象。可前往[数字敦煌](https://e-dunhuang.com/cave/10.0001/0001.0001.0320)参观原窟。

## 制作与运行

项目用原生 Canvas 和 Web Audio 编写。图层由 OpenAI 图像生成工具绘制，花雨、飘带、镜头和团花由程序驱动。配乐由 Python 合成。

将仓库下载到本地后打开 index.html 即可体验，也可以在项目目录运行以下命令，再用浏览器访问 [本地页面](http://127.0.0.1:8000/)。

```sh
python -m http.server 8000 --bind 127.0.0.1
```

如需重新合成配乐，可安装 NumPy、SciPy 和 FFmpeg 后运行以下命令。

```sh
python music.py
ffmpeg -i music.wav -b:a 192k music.mp3
```
